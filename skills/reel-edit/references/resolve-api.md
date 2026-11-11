# Resolve scripting gotchas

Verified on DaVinci Resolve Studio 21.1 (Windows). `scripts/resolve_kit.py` already handles each of these; read this when writing new Resolve code or when a kit call fails.

## Connecting

- External Python: `sys.path.append(r'C:/ProgramData/Blackmagic Design/DaVinci Resolve/Support/Developer/Scripting/Modules')`, then `DaVinciResolveScript.scriptapp('Resolve')`. Run without `python -I`: faster-whisper lives in user site-packages.
- The current timeline may be whatever Screen last opened. Select the reel by name; `SetCurrentTimeline` switches what Screen sees, so say so in the report.

## Inserting titles, comps and generators

- `InsertFusionTitleIntoTimeline`, `InsertFusionCompositionIntoTimeline` and `InsertGeneratorIntoTimeline` ripple-insert at the playhead on the **destination track** and push every unlocked track. On V1 they split and shift the footage.
- Only `MediaPool.AppendToTimeline` with `trackIndex` moves the destination. Append a throwaway clip to the target track, delete it, then insert. Inserting into a locked destination returns None.
- Lock every other track first and restore the original lock states after (`Kit.target`).
- Length: `Timeline.SetMarkInOut(in, out_inclusive, 'video')` (frames from the timeline start) makes the insert fill exactly that range. There is no API to trim or move a clip afterwards.
- A ripple delete (`DeleteClips(items, True)`) undoes a bad insert but leaves a through-edit where the clip was split.

## Fusion comps

- `ImportFusionComp` on a Fusion Composition clip replaces its comp in place; `AddFusionComp` adds another. Importing onto a `Rise_Captions` title keeps it a title.
- `.comp` files can't be imported into the Media Pool.
- `comp.Execute` runs Lua asynchronously; results arrive later. Gradients can't be set from Python. Edit gradients in an exported `.comp` and import it back.
- A Saver plus `comp.Render` from an external script writes nothing. Check visuals with `Project.ExportCurrentFrameAsStill`, which needs the Edit, Cut or Color page.
- Coordinates: rectangle mask Width is relative to image width and Height to image height; ellipse sizes are width-relative. Polyline points are fractions of width (X) and height (Y) from the centre. `Transform.Center` is an offset from the middle (0.5, 0.5 means no move), and Pivot only sets the scale/rotation centre.

## Generators

Generators (Solid Color and others) expose no properties through the API: crop, transform and color all return False. Build solids as a Fusion Composition with a Background node.

## Audio

- Clip properties via `SetProperty`: `AudioVolume` (dB), `AudioVoiceIsolationEnabled` / `AudioVoiceIsolationAmount` (0-100), `AudioDialogueLeveler*`.
- `AppendToTimeline` endFrame for an audio file counts in that file's own fps (24 for wav and mp3), not the timeline's.
- Measure the mix by rendering audio only: format `mp4`, codec `H264`, `ExportVideo: False` (the wav format lists no codecs through the API). Rendering switches Resolve to the Deliver page; `OpenPage('edit')` afterwards. The render leaves the project's render format at MP4/H.264.

## Transcription

- faster-whisper `turbo`, models in `C:/Users/Administrator/.t3/projects/video-editing/analysis/class-explanations/models`, CUDA `int8_float16`. Pass audio as a numpy array: the installed PyAV rejects faster-whisper's own decoder call.
- Build the timeline's audio from V1 clip offsets with ffmpeg `atrim` + `concat` (`Kit.timeline_audio`); the source file holds the whole class.
- Whisper writes Devanagari for Hindi. Romanize it by hand into Hinglish; garbled spans need a second pass on a narrow window.
