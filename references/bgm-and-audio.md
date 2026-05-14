# BGM And Audio

Human voice and useful environment sound are part of the story. Music supports them; it must not bury them.

## Speech Transcription

- Extract audio from every source video before selecting final speech ranges.
- Transcribe all human speech with the configured ASR provider.
- Default provider: Doubao Speech Recognition 2.0, replaceable by another ASR.
- Save transcript JSON under `analysis/transcripts/`.
- Save master subtitles to `analysis/subtitles/master.srt`.
- Keep environment sound labels separate from spoken subtitles.
- Redact request headers, API keys, and provider errors before logging.

## Dialogue Editing

- Protect sentence and thought boundaries.
- Add small head/tail padding around speech so words do not feel clipped.
- Important noisy speech may remain only with readable subtitles and careful BGM ducking.
- Reject final cuts where speech is cut mid-thought without intentional audio continuity.

## Audio Quality

Write `analysis/audio_quality.json` with:

- dialogue level and loudness notes
- obvious wind, engine rumble, room noise, clipping, and unusable noise
- sudden volume jumps
- low dialogue level
- music/dialogue masking risk
- repair recommendations for unsupported processing

Targets:

- dialogue around `-16 LUFS`
- true peak below `-1.5 dB`
- flag sudden dialogue jumps above `4 dB`
- BGM usually 10-18 dB below speech when voice is present

## BGM Analysis

Analyze all usable files in `music/bgm/` or the user-provided BGM folder before choosing music.

Accepted formats: `.mp3`, `.wav`, `.m4a`, `.aac`, `.flac`, `.ogg`.

Write `analysis/bgm_selection.json` with:

- path
- duration
- tempo estimate
- energy curve
- mood tags
- intro/outro usability
- beat drops or transition moments
- dialogue ducking risk
- license/source note status
- recommended use
- story-section fit

Write `analysis/music_cues.json` with 3-5 sections for long edits:

- section name and timeline range
- selected BGM and fallback
- target mood and BPM
- start point inside the track
- fade in/out
- beat cut or transition cue
- environment-sound bridge notes
- dialogue ducking notes

## Mood Mapping

- Opening hook: strong beat, impact, contrast sound, or short rhythmic cue.
- Citywalk/cafe/street: lo-fi, indie pop, city pop, 80-105 BPM.
- Food/busy street: funk, light hip-hop, disco, electronic groove, 95-120 BPM.
- Scenery/sunset/grand view: ambient, post-rock, cinematic piano, 60-90 BPM.
- Road/adventure: indie rock, drum-driven electronic, folk rock, 110-130 BPM.
- Family/memory/ending: piano, acoustic guitar, light strings, not overly sentimental.
- Funny/problem moment: native sound, pause contrast, or brief rhythmic cue.
