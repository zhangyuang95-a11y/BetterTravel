---
name: bettertravel
description: Create narrative-first cinematic travel vlog workflows from local video and photo folders. Use when Codex should fully understand every travel clip before editing, generate source_understanding JSON, material maps, story outlines, cleaned subtitles, multi-section BGM plans, quality reports, and VectCut/Jianying/CapCut draft instructions with safe provider credentials.
---

# BetterTravel

BetterTravel turns a local travel media folder into a narrative-first vlog workflow. It is a Codex skill plus a thin CLI helper. The CLI handles repeatable project hygiene; Codex still owns the creative decisions, source understanding, story structure, and draft orchestration.

Never put real API keys in skill files, project config, logs, JSON outputs, shell commands, or chat. Keep provider keys only in the current project's ignored `.env` file.

## Quick Start

Use the CLI from the skill directory when fixed setup or validation is needed:

```bash
scripts/bettertravel init --project /path/to/travel-project
scripts/bettertravel check-env --project /path/to/travel-project
scripts/bettertravel doctor --project /path/to/travel-project
scripts/bettertravel inventory --project /path/to/travel-project
scripts/bettertravel validate --project /path/to/travel-project
scripts/bettertravel fix-draft-paths --draft /path/to/jianying-draft --project /path/to/travel-project
```

Project media belongs in the project root or user-chosen source folders. Generated work belongs in `analysis/`, `drafts/`, `logs/`, `tool/`, and `output/`. Do not modify unrelated folders unless the user explicitly allows it. Sibling `.env` or BGM folders may be read only when the user explicitly points to them.

## Read References When Needed

- Source analysis: `references/material-understanding.md`
- Story, pacing, opening, subtitles, and effects: `references/narrative-editing.md`
- Speech, audio quality, and BGM: `references/bgm-and-audio.md`
- Provider defaults and secret handling: `references/providers-and-secrets.md`
- VectCut/Jianying/CapCut draft behavior: `references/vectcut-jianying.md`
- Hard validation rules: `references/quality-gates.md`

## Non-Negotiable Editing Rules

1. Understand every source video before selecting final clips.
2. Generate `analysis/source_understanding/{asset_id}.json` for every video, covering the whole timeline with no gaps.
3. Each source-understanding JSON must include event line, emotion line, music line, dense visual observations, 10-second summaries, speech/environment-sound notes, quality flags, reusable ranges, reject ranges, and edit roles.
4. Generate `analysis/material_map.json` and `analysis/story_outline.json` before creating any draft.
5. Organize the main story by time and event. The AI chooses the final duration in the 10-30 minute range, usually 12-18 minutes when material supports it.
6. Use recorded context or `trip-notes.md` when available: date/time, what just happened, where the traveler is going now, and what comes after.
7. In the main edit, one source video may appear only once and as one continuous range. The opening preview may reuse footage.
8. The first 0-6 seconds must use the strongest available visual/reaction/action with hook text.
9. The first 0-20 seconds must be a dense preview gallery or rapid sequence that proves the video is worth watching.
10. Remove black frames, waste shots, severe shake, severe blur, severe underexposure, unusable noise, and meaningless repetition.
11. Generate cleaned subtitles for all human speech. Remove fillers and repeated empty phrases while preserving meaning.
12. Use 3-5 BGM sections for long edits. Human voice wins: duck music under speech and preserve useful environment sound.
13. Write `analysis/edit_quality_report.json` before delivery. If hard failures remain, stop and report repair steps instead of claiming the draft is ready.

## Workflow

1. Initialize the project with `scripts/bettertravel init`, or create the same folders manually.
2. Inventory videos, photos, and BGM. Exclude generated folders such as `analysis/`, `drafts/`, `logs/`, `tool/`, `output/`, `jianying/`, and `capcut/`.
3. Sort material by metadata creation time, filename timecode, and folder order.
4. Read project notes such as `trip-notes.md` when present, especially per-clip date/time, previous event, current destination, and next plan.
5. Use visual understanding and ASR to complete every source-understanding JSON before global planning.
6. Build `material_map.json`, then `story_outline.json`. The outline must cite real source material and explain the selected duration.
7. Create speech-safe clip ranges from transcript sentence/thought boundaries. J-cuts and L-cuts are allowed only when the complete spoken idea remains audible.
8. Plan opening preview, main timeline, subtitles, BGM cues, ducking, title cards, route/place/price/tip cards, and supported effects.
9. Generate VectCut/Jianying/CapCut draft data only after source understanding, material map, story outline, subtitles, BGM plan, and quality reports exist.
10. Put final deliverables in `output/`: draft package or import instructions, master subtitles, delivery manifest, timeline JSON, and quality report.

## Default Providers

- Visual understanding, material selection, story planning, subtitle polishing: Volcengine Ark / Doubao Big Model 2.0 by default, replaceable by another multimodal planning provider.
- Speech transcription: Doubao Speech Recognition 2.0 by default, replaceable by another ASR provider.
- Draft generation: local VectCutAPI/CapCutAPI HTTP server by default, optional MCP when configured.
- BGM source: project `music/bgm/` by default, or a user-provided BGM folder.

Use `scripts/secret_store.py` from project pipeline code when provider keys are needed. Use `redact_secrets()` before logging provider errors.

## Draft Reliability

For Jianying/CapCut drafts, prefer absolute existing media paths or project-local linked/proxy assets. If the editor reports missing media, use:

```bash
scripts/bettertravel fix-draft-paths --draft /path/to/draft --project /path/to/travel-project
```

If VectCutAPI cannot apply stabilization, exposure, subtitle, BGM, transition, or effect operations, write the recommendation to analysis JSON instead of pretending it was applied.
