# Providers And Secrets

BetterTravel defaults to Doubao/Volcengine providers but must remain provider-replaceable.

## Default Visual Planning Provider

- Provider: Volcengine Ark / Doubao Big Model
- Model family: Doubao Big Model 2.0
- Example model: `doubao-seed-2-0-pro-260215`
- Base URL: `https://ark.cn-beijing.volces.com/api/v3`
- Typical endpoint: `/responses`
- Key source: project `.env`
- Env keys: `VOLCENGINE_ARK_API_KEY` or `ARK_API_KEY`

Use for visual understanding, material grouping, source scoring, story planning, title-card copy, subtitle polishing, and edit notes.

## Default Speech Provider

- Provider: Doubao Speech Recognition 2.0
- Mode: recording-file recognition
- Example endpoint: `https://openspeech.bytedance.com/api/v3/auc/bigmodel/recognize/flash`
- Resource ID: `volc.bigasr.auc_turbo`
- Auth header: `X-Api-Key`
- Key source: project `.env`
- Env keys: `DOUBAO_SPEECH_API_KEY` or `VOLCENGINE_SPEECH_API_KEY`

## Secret Rules

- Never write real keys to `SKILL.md`, README, config, logs, JSON, shell history, or chat.
- Do not ask users to paste real keys into chat.
- Put real keys only in the current project's ignored `.env`.
- Use `BETTERTRAVEL_ENV_FILE=/absolute/path/.env` when a project uses a sibling or non-standard `.env`.
- Pipeline code can import `scripts/secret_store.py` and call `get_doubao_ark_api_key()` or `get_doubao_speech_api_key()`.
- Always pass exception text through `redact_secrets()` before writing logs.

Safe project `.env` shape:

```bash
VOLCENGINE_ARK_API_KEY=...
DOUBAO_SPEECH_API_KEY=...
```

The CLI `check-env` command reports whether keys exist but never prints them.
