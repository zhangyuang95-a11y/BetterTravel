# VectCut / Jianying / CapCut

Use VectCutAPI as the default local draft backend. Do not include VectCutAPI in this repository.

Repository:

```text
https://github.com/sun-guannan/VectCutAPI
```

## Requirements

- Python 3.10+
- FFmpeg and FFprobe on `PATH`
- Jianying Pro or CapCut installed locally
- VectCutAPI cloned and installed locally when draft generation is needed

## Install VectCutAPI

```bash
git clone https://github.com/sun-guannan/VectCutAPI.git
cd VectCutAPI
python -m venv venv-capcut
source venv-capcut/bin/activate
pip install -r requirements.txt
pip install -r requirements-mcp.txt
cp config.json.example config.json
python capcut_server.py
```

Default HTTP endpoint: `http://127.0.0.1:9001`.

MCP mode is optional and should be used only when the client is configured for it.

## Draft Rules

- Do not generate a draft until source understanding, material map, story outline, subtitles, BGM plan, and quality reports exist.
- Put orchestration scripts and temporary draft requests in the project `tool/` or `drafts/` folders.
- Put delivery artifacts in `output/`.
- Prefer absolute existing source paths or project-local linked/proxy assets.
- Record unsupported operations as recommendations instead of claiming they were applied.

## Missing Media Recovery

If Jianying/CapCut reports missing media:

1. Confirm the draft being opened is the newest generated draft.
2. Confirm referenced source paths still exist.
3. Run `scripts/bettertravel fix-draft-paths --draft DRAFT --project PROJECT`.
4. If paths are valid but the editor still fails, regenerate the draft with project-local proxy assets.

The helper should only edit the specified draft directory and should map missing files by exact basename from the approved project folder.
