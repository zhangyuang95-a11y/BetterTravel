# Quality Gates

Treat these as hard requirements for every BetterTravel edit.

## Preflight

- Every source video has `analysis/source_understanding/{asset_id}.json`.
- Every source-understanding timeline covers 0 seconds to video end.
- `analysis/material_map.json` exists before story planning.
- `analysis/story_outline.json` exists before draft generation.
- Missing required understanding, map, or outline means stop and write repair steps.

## Narrative

- The edit has a clear beginning, progression, contrast/turn, useful takeaway, and emotional landing.
- The chosen duration is justified in `story_outline.json`.
- New information, visual, or emotion appears every 60-90 seconds.
- Pure itinerary, random montage, pure flight review, or landmark checklist fails.

## Opening

- 0-6 seconds uses one of the strongest visuals/reactions/actions.
- 0-20 seconds is a dense preview gallery or rapid sequence.
- Slow setup footage is allowed only if it is genuinely the strongest hook.

## Timeline

- Main edit is chronological by default.
- Main edit uses each source video once as one continuous range.
- Opening preview may reuse footage.
- Flashbacks/callbacks must be labeled in the plan.
- Dialogue must not be cut before the spoken idea finishes.

## Visual Quality

- No accidental black frames, severe underexposure, severe blur, unusable shake, or obvious waste segment in final.
- Write findings to `analysis/black_frame_report.json`.
- Include wide shots, medium shots, close-ups, practical details, reactions, and useful imperfections.

## Audio And Subtitles

- All human speech has subtitles.
- Subtitles remove filler while preserving meaning.
- Dialogue is around `-16 LUFS`; true peak stays below `-1.5 dB`.
- BGM is ducked under speech and must not mask dialogue.
- Useful environment sound is preserved when it carries place or emotion.

## BGM And Effects

- Long edits use 3-5 BGM sections.
- Music transitions use fades, beat cuts, J/L bridges, or environment-sound bridges.
- Effects serve content: route cards, price cards, location cards, tip cards, speed ramps, match cuts, subtle zooms, opening motion, color/exposure/stabilization notes.
- Flashy transition spam fails.

## Delivery

- Write `analysis/edit_quality_report.json` before final export.
- Put final artifacts in `output/`.
- If hard failures remain or external services are blocked, the quality report must say so clearly and include repair commands.
