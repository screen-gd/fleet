# Reel house style

The look of Screen's WST class reels (Hindi geography lessons cut to 60-90 s vertical reels). Values come from the finished reels: Conventional type of rain fall, Manus temp, Explanations, Rain shadow. When a reel on the timeline already sets one of these, the timeline wins.

## Language

Captions and on-screen text are **Hinglish**: Hindi words in Roman script, English terms as spoken. Devanagari never appears on screen. Spell common words one way: dhoop, baarish, paani, zyada, kyunki, hai, nahi, matlab, taraf, chattan.

## Frame

- 1080x1920, 30 fps, timeline starts 01:00:00:00.
- V1 footage punched in on the teacher: zoom about 2.4-3.0, tilt about 92 (Rain shadow 2.37, Conventional 3.01). Match the previous reel in the same series.
- **Top bar**: 300 px solid black across the top, the whole reel. A Fusion comp with one `Background` (`TopBarColor`) masked by `TopBarArea` (`assets/rain-shadow-water-cycle/top-bar.comp` in the video-editing project is the template). Generators can't be cropped by script.
- **Lower darkening** behind captions: an Adjustment Clip or a gradient vignette (clear at mid-frame, 78% black at the bottom) on the track under the captions.

## Intro title (first ~5 s)

Stacked `Rise_Captions` lines, one per track, starting staggered and ending together at the first spoken caption:

| Line | Example | Color | Style | LayoutSize | Center y |
|---|---|---|---|---|---|
| Topic | Rain Shadow Region | cyan (0, 0.92, 1) | Black Italic | 0.505 | 0.55 |
| Place | in Brazil | red (1, 0, 0.02) | Black | 0.505 | 0.47 |
| Part | Part 1 | white | Black | 0.696 | 0.375 |

Lines skip 8 frames of the Rise animation. Dim the footage 45% behind the title and fade the dim out at its end. When the teacher reads the question aloud at the start, the title replaces those captions.

## Captions

**Stacked blocks**, the TikTok style from Screen's reels:

- Each caption splits into lines of 1-3 words (~14 characters). A short last word ("hai") joins the line before.
- Each line is its own `Rise_Captions` clip on its own track (Captions 1-4), starting when it's spoken, so the block builds up word by word.
- A block holds up to 4 lines and clears all at once when the next block starts (or after a pause over 0.35 s).
- Line weights by position: Bold, SemiBold, SemiBold Italic, Light. Inter throughout.
- Lines alternate left and right of centre (x 0.44, 0.56, 0.43, 0.57). Keywords sit centred.
- Block top at y 0.425 (bottom-up), lines 0.056 apart, 0.07 around a keyword line. Tight leading with slight overlap is the look.
- **Keywords** get their own big line: Inter Black, LayoutSize up to 1.0, colored, glow kept. Cyan for things (Ocean, Cloud, Baarish, Highland, Paani, North East), yellow for Dhoop and Upar, green for Evaporate, red for the punchline or warning (Rok liya, zyada baarish nahi hoti, equator par).
- Size each line to fit 900 px: LayoutSize = min(base, 900 / (89 × characters)), base 0.738.
- Every line skips 11 frames of the Rise animation (`TimeSpeed1.Delay = -11`). The template's slow fade-in is too slow.
- Keep the template's gradient fill (`Type1 = 2`): it is the glow. Color a line by tinting the gradient stops.
- Over an animation panel, start blocks lower (y 0.30) so they clear it.

Screen often retimes and rewords captions by hand after a pass. Those edits are the source of truth for the next pass.

## SFX

`text_oneshot10.wav` (Media Pool root; file in `D:/Zaid/Editing/Assets/SOUND_PACK_VOL_1_48KHZ_24BIT`) on A2 at the start of every intro line and caption line, at -6 dB. At 0 dB the hits push the mix past 0 dBFS.

## Animations

Explanation sections get a diagram panel built in Fusion with `scripts/fusion_panel.py`:

- Full-screen black grid background under the panel (`D:/Zaid/Editing/Assets/05 Background/4_5861768977578988221.mp4` on V2) while the panel is up. Screen positions and zooms the panel clip himself.
- Flat, bright illustration on a 1000x660 rounded panel: gradient sky, ocean, land, simple trees, sun with turning rays.
- Labels are **pills**: Montserrat ExtraBold in a rounded colored tag that pops in (overshoot to 1.12, settle). Title pill navy at the top, drawn last so nothing covers it.
- Teach in **numbered steps** that match the speech ("1  Evaporation", "2  Cloud banta hai", "3  Hawa le jaati hai"), with drawn arrows for direction and short Hinglish tags.
- Each stage starts on the caption where the teacher says it. Key the timings to caption starts, not to a fresh transcript.
- End on the concept's name ("Rain Shadow Region"), and keep the last panel up to the final frame.

## Audio

- Voice (A1): Voice Isolation 50 on every clip; clip volume set so the mix lands at **-14 to -15 LUFS integrated, true peak at or below -1 dBFS** (Rain shadow: source -9.6 LUFS, clips at -5 dB).
- Music (A4 "BGM"): an instrumental from `D:/Zaid/Editing/Assets/04 BGM`, the full reel length, about -17 dB on the clip (≈15 LU under the voice). Screen it first: vocals rule a track out; prefer a steady bed (loudness range ≤ 3.5 LU) that starts right away; avoid reusing the previous reel's track in a series. Used so far: Screen Saver (Conventional), Flawed Mangoes – Dramamine (Explanations), Bass Vibes (Rain shadow).
