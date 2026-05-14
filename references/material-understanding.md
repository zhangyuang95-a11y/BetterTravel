# Material Understanding

Full source understanding is mandatory before story planning or drafting.

## Inventory

- Scan only the user-approved project/source folders.
- Exclude generated folders: `analysis/`, `drafts/`, `logs/`, `tool/`, `output/`, `jianying/`, `capcut/`, `.git/`, `.venv/`, `__pycache__/`.
- Sort source material by metadata creation time first, filename timecode second, and stable folder order third.
- Write inventory output to `analysis/material_inventory.json` when using the CLI.
- Read `trip-notes.md` when present. Prefer notes that map each filename to date/time, location, what just happened, where the traveler is going now, and what comes after.

## Per-Video Output

For every source video, create:

```text
analysis/source_understanding/{asset_id}.json
```

Each JSON must cover the full timeline from `0` to video end. Do not leave uncovered gaps. A 10-second summary layer is useful but is not enough by itself.

Required content:

- source path, asset id, duration, creation time, chronological order
- trip context from speech or notes: date/time, previous event, current destination, next plan
- dense visual observations every 2-3 seconds
- adaptive extra observations around speech, scene changes, strong action, strong emotion, important visuals, and bad frames
- 10-second summary blocks
- event line: exact ranges and what happens
- emotion line: fatigue, surprise, humor, awkwardness, wonder, tension, relief, intimacy, intensity
- music line: suitable mood, energy, BPM range, montage fit, slow-section fit, environment-sound value
- speech/transcript reference and subtitle need
- environment sounds worth preserving
- quality flags: black frame, blur, shake, underexposure, overexposure, noise, duplicate, waste segment
- reusable ranges and reject ranges
- edit roles: opening hook, preview gallery, main story, transition, info card, emotional landing, ending, reject

## Material Map

Generate `analysis/material_map.json` after all source-understanding files exist. Organize usable material by:

- chronological order
- location and route
- event and activity
- people and relationships
- emotion
- visual quality
- narrative value
- strongest opening shots
- strongest information points
- strongest emotional moments
- best transitions and ending shots

The story outline must cite material from this map. Do not invent chapters that the source material cannot support.

## Stop Conditions

Stop before story planning when:

- any source video lacks source-understanding JSON
- any source timeline has coverage gaps
- speech-heavy clips lack transcript coverage
- `analysis/material_map.json` is missing or is not based on all usable sources
