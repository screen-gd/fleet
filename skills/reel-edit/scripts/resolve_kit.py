"""DaVinci Resolve helpers for reel-edit: safe placement, stacked captions, SFX, audio checks, stills.

Import from a run script (add this folder to sys.path). Every function works on the
timeline you pass in; frames are relative to the timeline start unless named `record`.

    kit = Kit.connect('Rain shadow')          # switches Resolve to that timeline
    kit.backup(Path('analysis/my-reel'), 'before-captions')
    with kit.target(8) as place:              # every other track locked while inside
        item = place.title('Rise_Captions', 140, 163)
"""

from __future__ import annotations

import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

sys.path.append(r'C:/ProgramData/Blackmagic Design/DaVinci Resolve/Support/Developer/Scripting/Modules')
import DaVinciResolveScript as dvr  # noqa: E402

CANVAS = Path(tempfile.gettempdir()) / 'reel-edit-transparent-1080x1920.png'   # insert placeholder
WHISPER_MODELS = Path(r'C:/Users/Administrator/.t3/projects/video-editing/analysis/class-explanations/models')
CYAN, RED, GREEN, YELLOW = (0, 0.92, 1), (1, 0, 0.02), (0, 1, 0.62), (1, 0.84, 0)


class Kit:
    """One project + timeline, with the helpers that need both."""

    def __init__(self, resolve, project, timeline):
        self.resolve, self.project, self.timeline = resolve, project, timeline
        self.pool = project.GetMediaPool()
        self.zero = timeline.GetStartFrame()
        self.fps = float(timeline.GetSetting('timelineFrameRate'))

    @classmethod
    def connect(cls, timeline_name: str | None = None) -> 'Kit':
        resolve = dvr.scriptapp('Resolve')
        assert resolve, 'Resolve is not running (or external scripting is off)'
        project = resolve.GetProjectManager().GetCurrentProject()
        timeline = project.GetCurrentTimeline()
        if timeline_name and timeline.GetName() != timeline_name:
            timeline = next(project.GetTimelineByIndex(i) for i in range(1, project.GetTimelineCount() + 1)
                            if project.GetTimelineByIndex(i).GetName() == timeline_name)
            assert project.SetCurrentTimeline(timeline)
        return cls(resolve, project, timeline)

    # Basics ------------------------------------------------------------------------

    def timecode(self, frame: int) -> str:
        """Timecode for a frame relative to the timeline start (assumes a 01:00:00:00 start)."""
        fps = round(self.fps)
        seconds, frames = divmod(frame, fps)
        return f'01:{seconds // 60:02d}:{seconds % 60:02d}:{frames:02d}'

    def backup(self, folder: Path, label: str) -> Path:
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f'{label}.drt'
        assert self.timeline.Export(str(path), self.resolve.EXPORT_DRT)
        return path

    def items(self, kind: str = 'video', track: int | None = None, name: str | None = None) -> list:
        tracks = [track] if track else range(1, self.timeline.GetTrackCount(kind) + 1)
        return [c for t in tracks for c in self.timeline.GetItemListInTrack(kind, t)
                if name is None or c.GetName() == name]

    def ensure_tracks(self, kind: str, count: int, subtype: str = 'stereo') -> None:
        while self.timeline.GetTrackCount(kind) < count:
            self.timeline.AddTrack(kind, subtype) if kind == 'audio' else self.timeline.AddTrack(kind)

    def find_clip(self, name: str, folder=None):
        folder = folder or self.pool.GetRootFolder()
        for clip in folder.GetClipList():
            if clip.GetName() == name:
                return clip
        for sub in folder.GetSubFolderList():
            if clip := self.find_clip(name, sub):
                return clip
        return None

    def save(self) -> None:
        assert self.resolve.GetProjectManager().SaveProject()

    # Placement ---------------------------------------------------------------------

    @contextmanager
    def target(self, track: int):
        """Make `track` the insert destination with every other track locked; restore locks after.

        Inserting a title, comp or generator ripples every unlocked track and always lands
        on the destination track, which only an append changes. So: lock the rest, append a
        throwaway clip to the track, delete it, then insert inside timeline In/Out marks.
        """
        if not CANVAS.exists():
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i',
                            'color=c=black@0.0:s=1080x1920,format=rgba', '-frames:v', '1', str(CANVAS)], check=True)
        self.ensure_tracks('video', track)
        timeline = self.timeline
        locks = {(kind, i): timeline.GetIsTrackLocked(kind, i)
                 for kind in ('video', 'audio') for i in range(1, timeline.GetTrackCount(kind) + 1)}
        canvas = self.pool.ImportMedia([str(CANVAS)])[0]
        try:
            for (kind, i) in locks:
                timeline.SetTrackLock(kind, i, not (kind == 'video' and i == track))
            placeholder = self.pool.AppendToTimeline([{'mediaPoolItem': canvas, 'trackIndex': track,
                                                       'recordFrame': timeline.GetEndFrame() + 300,
                                                       'mediaType': 1}])[0]
            assert timeline.DeleteClips([placeholder], False)
            yield _Placer(self, track)
        finally:
            timeline.ClearMarkInOut()
            for (kind, i), locked in locks.items():
                timeline.SetTrackLock(kind, i, locked)
            self.pool.DeleteClips([canvas])

    # Captions ----------------------------------------------------------------------

    @staticmethod
    def rise_caption(item, text: str, style: str, x: float, y: float, size: float,
                     color: tuple | None = None, skip: int = 11) -> None:
        """Style a Rise_Captions title: text, Inter weight, position, size, glow-keeping color."""
        comp = item.GetFusionCompByIndex(1)
        # Delay -skip equals trimming the head by `skip` frames without moving the clip.
        comp.FindTool('TimeSpeed1').SetInput('Delay', -skip)
        tool = comp.FindTool('Text1')
        tool.SetInput('StyledText', text)
        tool.SetInput('Font', 'Inter')
        tool.SetInput('Style', style)
        tool.SetInput('Center', {1: x, 2: y, 3: 0.0})
        tool.SetInput('LayoutSize', size)
        if color:
            recolor_rise(item, color)

    def place_stacked_captions(self, captions: list, tracks=(8, 9, 10, 11), keywords: dict | None = None,
                               top_y: float = 0.425, low_from: int | None = None, low_y: float = 0.30) -> list:
        """Place (start, end, text) captions as stacked blocks; returns the placed lines.

        low_from: blocks starting at or after this frame use low_y (to clear a panel).
        """
        lines = stack_lines(captions, keywords or KEYWORDS, top_y, low_from, low_y, tracks)
        for track in tracks:
            with self.target(track) as place:
                for line in (l for l in lines if l['track'] == track):
                    item = place.title('Rise_Captions', line['start'], line['end'])
                    self.rise_caption(item, line['text'], line['style'], line['x'], line['y'], line['size'],
                                      line['color'])
                    item.SetClipColor('Orange')
        return lines

    def caption_texts(self, tracks) -> list:
        """(start, end, text) for enabled Rise_Captions on the given tracks, oldest first."""
        out = []
        for track in tracks:
            for c in self.timeline.GetItemListInTrack('video', track):
                if c.GetName() == 'Rise_Captions' and c.GetClipEnabled():
                    text = c.GetFusionCompByIndex(1).FindTool('Text1').GetInput('StyledText')
                    out.append((c.GetStart() - self.zero, c.GetEnd() - self.zero, text.replace('\n', ' ').strip()))
        return sorted(out)

    # Audio ---------------------------------------------------------------------------

    def oneshots(self, frames, track: int = 2, name: str = 'text_oneshot10.wav', volume: float = -6.0) -> list:
        """One SFX per frame. Audio endFrame counts in the file's own fps (24 for wav/mp3)."""
        self.ensure_tracks('audio', track)
        sound = self.find_clip(name)
        assert sound, f'{name} is not in the Media Pool'
        length = float(sound.GetClipProperty('Frames') or 5)
        placed = self.pool.AppendToTimeline([{'mediaPoolItem': sound, 'startFrame': 0, 'endFrame': length - 1,
                                              'trackIndex': track, 'mediaType': 2,
                                              'recordFrame': self.zero + f} for f in sorted(set(frames))])
        for clip in placed:
            clip.SetProperty('AudioVolumeEnabled', True)
            clip.SetProperty('AudioVolume', volume)
        return placed

    def add_music(self, path: str, track: int = 4, volume: float = -17.0, bin_path=('Geog', 'Edits')):
        """Music bed from the timeline start to its end, on its own track."""
        self.ensure_tracks('audio', track)
        assert not self.timeline.GetItemListInTrack('audio', track), f'A{track} is not empty'
        folder = self.pool.GetRootFolder()
        for name in bin_path:
            folder = next((f for f in folder.GetSubFolderList() if f.GetName() == name), folder)
        previous = self.pool.GetCurrentFolder()
        self.pool.SetCurrentFolder(folder)
        song = self.pool.ImportMedia([path])[0]
        self.pool.SetCurrentFolder(previous)
        length = self.timeline.GetEndFrame() - self.zero
        fps = float(song.GetClipProperty('FPS') or 24)
        clip = self.pool.AppendToTimeline([{'mediaPoolItem': song, 'startFrame': 0, 'endFrame': length * fps / self.fps,
                                            'trackIndex': track, 'mediaType': 2, 'recordFrame': self.zero}])[0]
        assert clip.GetEnd() == self.timeline.GetEndFrame(), (clip.GetEnd(), self.timeline.GetEndFrame())
        clip.SetProperty('AudioVolumeEnabled', True)
        clip.SetProperty('AudioVolume', volume)
        self.timeline.SetTrackName('audio', track, 'BGM')
        return clip

    def clean_voice(self, track: int = 1, isolation: int = 50, volume: float | None = None) -> None:
        for clip in self.timeline.GetItemListInTrack('audio', track):
            clip.SetProperty('AudioVoiceIsolationEnabled', True)
            clip.SetProperty('AudioVoiceIsolationAmount', isolation)
            if volume is not None:
                clip.SetProperty('AudioVolumeEnabled', True)
                clip.SetProperty('AudioVolume', volume)

    def measure_mix(self, folder: Path, name: str = 'mix-check') -> dict:
        """Render the timeline's audio and return integrated loudness and true peak.

        Rendering switches Resolve to the Deliver page; this switches back to Edit.
        """
        folder.mkdir(parents=True, exist_ok=True)
        p = self.project
        assert p.SetCurrentRenderFormatAndCodec('mp4', 'H264')
        p.SetRenderSettings({'SelectAllFrames': True, 'TargetDir': os.path.realpath(folder), 'CustomName': name,
                             'ExportVideo': False, 'ExportAudio': True})
        job = p.AddRenderJob()
        p.StartRendering([job])
        time.sleep(2)
        while p.IsRenderingInProgress():
            time.sleep(1)
        p.DeleteRenderJob(job)
        self.resolve.OpenPage('edit')
        log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(folder / f'{name}.mp4'), '-vn', '-af',
                              'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'],
                             capture_output=True, text=True).stderr
        summary = log[log.rindex('Summary'):]
        return {'lufs': float(re.search(r'I:\s+(-?[\d.]+)', summary).group(1)),
                'true_peak': float(re.search(r'Peak:\s+(-?[\d.]+)', summary).group(1))}

    def timeline_audio(self, source: str, out: Path, track: int = 1) -> Path:
        """16 kHz mono WAV of what the timeline plays from `source`, cut for cut, for transcription."""
        clips = [(c.GetStart(), c.GetEnd(), c.GetLeftOffset()) for c in self.timeline.GetItemListInTrack('video', track)]
        parts = ';'.join(f'[0:a]atrim=start={o / self.fps}:end={(o + e - s) / self.fps},asetpts=PTS-STARTPTS[a{i}]'
                         for i, (s, e, o) in enumerate(clips))
        joined = ''.join(f'[a{i}]' for i in range(len(clips))) + f'concat=n={len(clips)}:v=0:a=1,aresample=16000,pan=mono|c0=c0[out]'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', source, '-filter_complex', parts + ';' + joined,
                        '-map', '[out]', str(out)], check=True)
        return out

    # Checking ------------------------------------------------------------------------

    def stills(self, frames, folder: Path, crop: str | None = None, width: int = 300) -> Path:
        """Export the composited frame at each timeline frame and tile them into one sheet."""
        folder.mkdir(parents=True, exist_ok=True)
        if self.resolve.GetCurrentPage() not in ('edit', 'cut', 'color'):
            self.resolve.OpenPage('edit')
        paths = []
        for frame in frames:
            self.timeline.SetCurrentTimecode(self.timecode(frame))
            time.sleep(1.3)
            path = folder / f'still-{frame:05d}.png'
            assert self.project.ExportCurrentFrameAsStill(str(path))
            paths.append(path)
        inputs = [arg for p in paths for arg in ('-i', str(p))]
        scale = ''.join(f'[{i}]{crop + "," if crop else ""}scale={width}:-1[s{i}];' for i in range(len(paths)))
        stack = ''.join(f'[s{i}]' for i in range(len(paths))) + (f'hstack={len(paths)}' if len(paths) > 1 else 'null')
        sheet = folder / 'sheet.jpg'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', scale + stack, str(sheet)],
                       check=True)
        return sheet


class _Placer:
    """Inserts on the locked-in destination track at exact frames (start inclusive, end exclusive)."""

    def __init__(self, kit: Kit, track: int):
        self.kit, self.track = kit, track

    def _insert(self, a: int, b: int, make):
        t = self.kit.timeline
        assert t.SetMarkInOut(a, b - 1, 'video')
        assert t.SetCurrentTimecode(self.kit.timecode(a))
        item = make()
        assert item and item.GetTrackTypeAndIndex() == ['video', self.track], 'insert missed the target track'
        assert (item.GetStart(), item.GetEnd()) == (self.kit.zero + a, self.kit.zero + b), (item.GetStart(), item.GetEnd())
        return item

    def title(self, name: str, a: int, b: int):
        return self._insert(a, b, lambda: self.kit.timeline.InsertFusionTitleIntoTimeline(name))

    def comp(self, a: int, b: int, comp_file: Path | None = None, name: str | None = None):
        """Fusion Composition clip; loads comp_file into it when given (import replaces in place)."""
        item = self._insert(a, b, self.kit.timeline.InsertFusionCompositionIntoTimeline)
        if comp_file:
            assert item.ImportFusionComp(str(comp_file))
        if name:
            item.RenameFusionCompByName(item.GetFusionCompNameList()[0], name)
            item.SetName(name)
        return item


# Caption layout --------------------------------------------------------------------

KEYWORDS = {
    'ocean': CYAN, 'cloud': CYAN, 'baarish': CYAN, 'water cycle': CYAN, 'highland': CYAN, 'paani': CYAN,
    'north east': CYAN, 'dhoop': YELLOW, 'upar': YELLOW, 'evaporate': GREEN, 'rok liya': RED,
}
X_OFFSETS = (0.44, 0.56, 0.43, 0.57)
STYLES = ('Bold', 'SemiBold', 'SemiBold Italic', 'Light')


def split_lines(text: str) -> list[str]:
    """Greedy 1-3 word lines of at most ~14 characters; a short last word joins the line before."""
    lines: list[list[str]] = []
    for word in text.split():
        if lines and len(lines[-1]) < 3 and len(' '.join(lines[-1] + [word])) <= 14:
            lines[-1].append(word)
        else:
            lines.append([word])
    if len(lines) > 1 and len(lines[-1]) == 1 and len(lines[-1][0]) <= 4:
        last = lines.pop()
        lines[-1] += last
    return [' '.join(line) for line in lines]


def stack_lines(captions, keywords, top_y=0.425, low_from=None, low_y=0.30, tracks=(8, 9, 10, 11),
                step=0.056, key_step=0.07, gap=10.5) -> list[dict]:
    """Turn (start, end, text) captions into timed lines grouped in blocks of up to len(tracks)."""
    blocks: list[list[dict]] = []
    previous_end = None
    for start, end, text in captions:
        color = keywords.get(text.lower().strip('?!.'))
        parts = split_lines(text)
        total, done, lines = sum(len(p) for p in parts), 0, []
        for part in parts:
            lines.append({'start': round(start + (end - start) * done / total), 'text': part, 'color': color,
                          'caption_end': end})
            done += len(part)
        if not blocks or previous_end is None or start - previous_end > gap or len(blocks[-1]) + len(lines) > len(tracks):
            blocks.append([])
        blocks[-1].extend(lines)
        previous_end = end
    for i, block in enumerate(blocks):
        natural_end = max(line['caption_end'] for line in block)
        next_start = blocks[i + 1][0]['start'] if i + 1 < len(blocks) else natural_end
        end = next_start if next_start - natural_end <= gap else natural_end
        y = low_y if low_from is not None and block[0]['start'] >= low_from else top_y
        for n, line in enumerate(block):
            line['end'], line['track'] = end, tracks[n]
            line['size'] = min(1.0 if line['color'] else 0.738, 900 / (89 * len(line['text'])))
            line['style'] = 'Black' if line['color'] else STYLES[n % len(STYLES)]
            line['x'] = 0.5 if line['color'] else X_OFFSETS[n % len(X_OFFSETS)]
            if n:
                y -= key_step if line['color'] or block[n - 1]['color'] else step
            line['y'] = y
    return [line for block in blocks for line in block]


def recolor_rise(item, color) -> None:
    """Tint a Rise_Captions title and keep its glow.

    The glow is the template's gradient fill across the soft edge, so a solid fill loses it.
    Gradients can't be set over the scripting bridge (and comp.Execute Lua runs async), so
    export the comp, write tinted stops, and import it back; the clip stays a title.
    """
    stops = ', '.join(f'[{pos}] = {{ {color[0] * k:.3f}, {color[1] * k:.3f}, {color[2] * k:.3f}, 1 }}'
                      for pos, k in ((0, 0.26), (0.164, 0.69), (0.343, 0.91), (0.473, 1)))
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'caption.comp'
        assert item.ExportFusionComp(str(path), 1)
        text = path.read_text(encoding='utf-8')
        text = re.sub(r'ShadingGradient1 = Input \{\s*Value = Gradient \{.*?\}\s*\},\s*\},', '', text, count=1, flags=re.S)
        text, count = re.subn(r'Type1 = Input \{ Value = \d+, \},',
                              lambda m: 'Type1 = Input { Value = 2, },\nShadingGradient1 = Input { Value = Gradient '
                                        f'{{ Colors = {{ {stops} }} }}, }},', text, count=1)
        assert count == 1
        path.write_text(text, encoding='utf-8')
        assert item.ImportFusionComp(str(path))


# Transcription and music screening ---------------------------------------------------

def transcribe(wav: Path, language: str = 'hi', start: float = 0, end: float | None = None) -> list:
    """Word timings [(start_s, end_s, word)] with faster-whisper turbo on the GPU.

    Reads the WAV with numpy (this PyAV build rejects faster-whisper's own decoder call).
    """
    import wave
    import numpy as np
    os.add_dll_directory(r'C:/Program Files/Blackmagic Design/DaVinci Resolve')
    from faster_whisper import WhisperModel
    with wave.open(str(wav), 'rb') as source:
        rate = source.getframerate()
        audio = np.frombuffer(source.readframes(source.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    audio = audio[int(start * rate): int(end * rate) if end else None]
    model = WhisperModel('turbo', device='cuda', compute_type='int8_float16', download_root=str(WHISPER_MODELS))
    segments, _ = model.transcribe(audio, language=language, beam_size=5, word_timestamps=True,
                                   condition_on_previous_text=False)
    return [(start + w.start, start + w.end, w.word.strip()) for s in segments for w in s.words]


def screen_music(path: str) -> dict:
    """Vocals, steadiness and brightness of a music file, for picking a bed under speech."""
    def ffmpeg(*args):
        return subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *args], capture_output=True, text=True).stderr
    log = ffmpeg('-t', '95', '-i', path, '-vn', '-af', 'ebur128=framelog=quiet', '-f', 'null', '-')
    lra = float(re.findall(r'LRA:\s+([\d.]+)', log)[-1])
    with tempfile.TemporaryDirectory() as folder:
        sample = Path(folder) / 'sample.wav'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '30', '-t', '40', '-i', path, '-vn', '-ac', '1',
                        '-ar', '16000', str(sample)], check=True)
        words = transcribe(sample, language=None)
    return {'path': path, 'lra': lra, 'vocal_words': len(words), 'sample': ' '.join(w[2] for w in words)[:80]}


if __name__ == '__main__':
    # Read-only smoke check: connect and describe the current timeline.
    kit = Kit.connect()
    t = kit.timeline
    print(json.dumps({'project': kit.project.GetName(), 'timeline': t.GetName(), 'fps': kit.fps,
                      'length': t.GetEndFrame() - kit.zero,
                      'tracks': {f'{k[0]}{i}': [t.GetTrackName(k, i), len(t.GetItemListInTrack(k, i))]
                                 for k in ('video', 'audio') for i in range(1, t.GetTrackCount(k) + 1)}}, indent=1))
