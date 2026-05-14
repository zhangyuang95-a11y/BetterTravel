# BetterTravel

BetterTravel 是一个面向 Codex 的旅行 Vlog 剪辑 skill，附带一个极薄 CLI。它的目标不是“一键模板剪片”，而是让 Codex 按稳定、严格、叙事优先的方式处理旅行素材：先完整理解每个视频，再做素材地图、故事大纲、字幕、BGM、质量检查和 VectCut/剪映/CapCut 草稿。

## 适合什么

- 旅行、城市漫游、亲子/情侣/朋友出行、探店、路线记录类 Vlog。
- 本地有一批视频和照片，希望 Codex 帮你剪成 10-30 分钟横版叙事片。
- 需要剪映/CapCut 草稿、字幕、素材清单、质量报告，而不是只要一个粗糙时间线。

## 核心原则

- 先理解，后剪辑：每个源视频都要生成 `source_understanding` JSON。
- 先故事，后草稿：必须先有 `material_map.json` 和 `story_outline.json`。
- 正片同一个源视频只能出现一次，并且是一段连续范围；片头预告可以复用。
- 0-6 秒必须是最强画面，0-20 秒必须是高密度预告快切。
- 字幕要清洗口头禅和废话，保留原意，不机械逐字堆砌。
- BGM 分 3-5 段，人声永远优先，音乐不能盖对白。
- 黑场、废片、严重抖动、严重欠曝、无意义重复不能进入正片。

## 素材质量决定上限

BetterTravel 可以帮你组织叙事、筛掉废片、清洗字幕、设计音乐和草稿，但它不能把完全没有信息、严重糊掉、全程抖动、黑场、过曝、收音很差的素材变成高级大片。素材质量越高，剪出来的效果越好。

强烈建议拍摄时做到：

- 尽量拍清楚：光线足、镜头稳定、主体完整、横版 16:9 优先。
- 多拍建立镜头：街道、地标、交通、招牌、菜单、票据、价格、地图、天气、人和环境的关系。
- 多拍情绪和反应：惊喜、累、尴尬、好吃、失望、赶路、排队、迷路、到达。
- 每个地点或事件至少留一条“交代上下文”的视频。

最推荐的方式是：每条关键视频开头或结尾，对着镜头或用旁白说清楚：

```text
现在是几月几号、几点钟。
我们刚刚做完了什么。
我们现在在哪里，接下来要去干嘛。
干完这个之后，还计划去哪里或做什么。
```

例如：

```text
现在是 5 月 14 日下午 3 点，我们刚逛完玛利亚广场。
现在准备去英国花园走一圈，之后晚上去吃猪肘。
```

如果当时没有录这类说明，也可以在项目根目录放一个 `trip-notes.md`，按视频文件名补充时间、地点、刚做完什么、接下来去哪。Codex 会更容易剪出清楚的事件线和情绪线。

## 安装到 Codex

把这个仓库放到 Codex skills 目录，例如：

```bash
cd ~/.codex/skills
git clone https://github.com/YOUR_NAME/bettertravel.git bettertravel
```

然后在 Codex 里这样使用：

```text
使用 $bettertravel 剪这个旅行素材文件夹：
1. 先完整理解每个视频素材，不要直接剪
2. 每个视频生成 source_understanding JSON，包含事件线、情绪线、音乐线
3. 生成 material_map.json 和 story_outline.json
4. 按时间和事件组织完整叙事，时长由 AI 判断，10-30 分钟
5. 正片同一个源视频只能出现一次，片头预告除外
6. 片头 0-6 秒必须用最强画面，0-20 秒做高密度图库快切
7. 生成字幕，去掉口头禅和废话
8. BGM 分 3-5 段，不能盖人声
9. 去掉黑场、废片、严重抖动和无意义重复
10. 生成 VectCut/剪映草稿，最终文件放 output
```

## 环境要求

- Python 3.10+
- FFmpeg / FFprobe
- 剪映专业版或 CapCut 国际版
- 可选：VectCutAPI，用于生成剪映/CapCut 草稿
- 可选默认 provider：Volcengine Ark / Doubao Big Model 2.0、Doubao Speech Recognition 2.0

## 需要的两个 API Key

BetterTravel 默认使用两个不同类型的火山引擎/Doubao API。它们不是同一个 key。

1. `VOLCENGINE_ARK_API_KEY`

   - 类型：火山方舟 / Volcengine Ark 的模型调用 API Key。
   - 用途：视觉理解、素材摘要、故事规划、标题/字幕润色、剪辑决策。
   - 获取位置：登录 [火山方舟控制台](https://console.volcengine.com/ark)，在 API Key 管理中创建或查看；如果要固定模型调用，也需要在方舟里创建/选择推理接入点 Endpoint。
   - 官方文档：[火山方舟管理 API Key](https://www.volcengine.com/docs/82379/1361424)。

2. `DOUBAO_SPEECH_API_KEY`

   - 类型：豆包语音 / Doubao Speech 的语音识别 API Key，也就是 ASR 用的 `X-Api-Key`。
   - 用途：把视频里的人声转写成 transcript 和 SRT 字幕。
   - 获取位置：登录 [豆包语音控制台](https://console.volcengine.com/speech)，开通语音识别大模型相关能力，获取 API Key；录音文件极速版识别通常使用资源 ID `volc.bigasr.auc_turbo`。
   - 官方文档：[大模型录音文件极速版识别 API](https://www.volcengine.com/docs/6561/1631584)。

写入项目 `.env`：

```bash
VOLCENGINE_ARK_API_KEY=<your_ark_key>
DOUBAO_SPEECH_API_KEY=<your_speech_key>
```

不要把 `.env` 提交到 Git，也不要把真实 key 发到聊天里。

安装 VectCutAPI：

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

默认 HTTP 地址是 `http://127.0.0.1:9001`。

## 项目初始化

```bash
~/.codex/skills/bettertravel/scripts/bettertravel init --project /path/to/travel-project
```

初始化后会创建：

```text
analysis/
drafts/
logs/
tool/
output/
music/bgm/
music/licenses/
config.yaml
.env.example
.gitignore
```

把真实密钥写入项目里的 `.env`，不要提交到 Git：

```bash
VOLCENGINE_ARK_API_KEY=<your_ark_key>
DOUBAO_SPEECH_API_KEY=<your_speech_key>
```

检查密钥是否存在，不会打印密钥：

```bash
~/.codex/skills/bettertravel/scripts/bettertravel check-env --project /path/to/travel-project
```

## CLI

CLI 只负责固定、可重复、容易出错的工程动作，不替代 Codex 的素材理解和剪辑判断。

```bash
scripts/bettertravel init --project PATH
scripts/bettertravel check-env --project PATH
scripts/bettertravel doctor --project PATH
scripts/bettertravel inventory --project PATH
scripts/bettertravel validate --project PATH
scripts/bettertravel fix-draft-paths --draft DRAFT_PATH --project PATH
```

- `init`：创建项目结构和默认配置。
- `check-env`：检查 Doubao/Volcengine key 是否存在，不打印密钥。
- `doctor`：检查 Python、FFmpeg、VectCutAPI、剪映/CapCut 和本地 API 状态。
- `inventory`：扫描项目素材，排除生成目录，写入 `analysis/material_inventory.json`。
- `validate`：检查分析文件、字幕、BGM、质量报告和交付清单是否完整。
- `fix-draft-paths`：在剪映/CapCut 草稿 JSON 中把丢失素材路径映射回项目内同名素材。

## 输出文件

典型交付包含：

```text
analysis/source_understanding/{asset_id}.json
analysis/transcripts/*.json
analysis/subtitles/master.srt
analysis/material_map.json
analysis/story_outline.json
analysis/bgm_selection.json
analysis/music_cues.json
analysis/audio_quality.json
analysis/black_frame_report.json
analysis/timeline_usage.json
analysis/edit_quality_report.json
output/vectcut_timeline.json
output/master.srt
output/delivery_manifest.json
output/edit_quality_report.json
```

如果 VectCutAPI 或剪映不可用，Codex 应输出可恢复的草稿请求包和明确修复说明，而不是假装已经交付成功。

## 剪映/CapCut 草稿与素材丢失

优先让草稿引用仍然存在的绝对路径，或项目内的链接/代理素材。如果剪映提示素材丢失：

```bash
scripts/bettertravel fix-draft-paths --draft /path/to/draft --project /path/to/travel-project
```

这个命令只会检查并修改指定草稿目录里的 JSON 文件。它会按文件名在项目内寻找对应素材，找不到时只报告，不会猜测或改动其它文件夹。

## 隐私与安全

- 不要把真实 `.env`、素材、草稿、BGM 授权文件提交到 Git。
- 不要让 Codex 在聊天、日志或 JSON 中输出真实 API key。
- `scripts/secret_store.py` 会从项目 `.env` 读取 key，并提供日志脱敏工具。

## License

Apache License 2.0

---

# BetterTravel

BetterTravel is a Codex skill for narrative-first travel vlog editing, with a very small helper CLI. It is not a one-click template editor. It helps Codex follow a strict workflow: understand every source clip, build a material map, write a story outline, clean subtitles, plan multi-section BGM, run quality gates, and generate VectCut/Jianying/CapCut draft instructions.

## Best For

- Travel vlogs, city walks, family trips, route diaries, food trips, and local experience videos.
- Local video/photo folders that should become a 10-30 minute horizontal narrative vlog.
- Deliverables such as CapCut/Jianying drafts, subtitles, material maps, and quality reports.

## Core Rules

- Understand first, edit later: every source video needs a `source_understanding` JSON.
- Story before draft: generate `material_map.json` and `story_outline.json` before any draft.
- In the main edit, each source video may appear only once as one continuous range; the opening preview may reuse footage.
- The first 0-6 seconds must use the strongest visual, and the first 0-20 seconds must be a dense preview.
- Subtitles should remove fillers and repeated empty phrases while preserving meaning.
- Use 3-5 BGM sections for long edits. Voice always wins; music must not mask dialogue.
- Black frames, waste shots, severe shake, severe underexposure, and meaningless repetition must not enter the main edit.

## Source Quality Sets The Ceiling

BetterTravel can organize the story, reject weak footage, clean subtitles, plan music, and generate draft instructions. It cannot magically turn footage with no information, severe blur, constant shake, black frames, blown highlights, or unusable audio into a premium film. Better source material makes a better edit.

Recommended shooting habits:

- Keep footage clear: enough light, stable camera, complete subject, preferably horizontal 16:9.
- Capture establishing shots: streets, landmarks, transport, signs, menus, tickets, prices, maps, weather, and people inside the environment.
- Capture emotion and reactions: surprise, fatigue, awkwardness, delight, disappointment, waiting, getting lost, arriving.
- Record at least one context clip for each place or event.

For every important video, say this on camera or in voiceover near the beginning or end:

```text
What date and time is it?
What did we just finish doing?
Where are we now, and what are we going to do next?
After that, where are we going or what are we doing?
```

Example:

```text
It is May 14 at 3 PM. We just finished Marienplatz.
Now we are going to walk through the English Garden, then eat pork knuckle tonight.
```

If those notes were not recorded, add a `trip-notes.md` file in the project root with filenames, date/time, location, what just happened, what happens next, and later plans. Codex can then build a much clearer event line and emotion line.

## Install In Codex

Clone this repository into your Codex skills directory:

```bash
cd ~/.codex/skills
git clone https://github.com/YOUR_NAME/bettertravel.git bettertravel
```

Then ask Codex:

```text
Use $bettertravel to edit this travel media folder.
Fully understand every video first, generate source_understanding JSON,
create material_map.json and story_outline.json, clean subtitles,
plan 3-5 BGM sections, remove bad footage, and generate a VectCut/CapCut draft.
```

## Requirements

- Python 3.10+
- FFmpeg / FFprobe
- Jianying Pro or CapCut
- Optional: VectCutAPI for draft generation
- Optional default providers: Volcengine Ark / Doubao Big Model 2.0 and Doubao Speech Recognition 2.0

## The Two API Keys

BetterTravel uses two different Volcengine/Doubao API keys by default. They are not the same key.

1. `VOLCENGINE_ARK_API_KEY`

   - Type: Volcengine Ark model-calling API Key.
   - Used for: visual understanding, material summaries, story planning, title/subtitle polishing, and edit decisions.
   - Where to find it: log in to the [Volcengine Ark console](https://console.volcengine.com/ark), then create or view an API Key in API Key management. If you want a fixed model endpoint, create/select an Ark inference Endpoint too.
   - Official docs: [Volcengine Ark API Key management](https://www.volcengine.com/docs/82379/1361424).

2. `DOUBAO_SPEECH_API_KEY`

   - Type: Doubao Speech ASR API Key, used as the speech recognition `X-Api-Key`.
   - Used for: turning spoken audio from videos into transcripts and SRT subtitles.
   - Where to find it: log in to the [Doubao Speech console](https://console.volcengine.com/speech), enable the speech-recognition model service, and get the API Key. The fast recording-file ASR API commonly uses resource ID `volc.bigasr.auc_turbo`.
   - Official docs: [Large-model recording-file fast recognition API](https://www.volcengine.com/docs/6561/1631584).

Put them in the project `.env`:

```bash
VOLCENGINE_ARK_API_KEY=<your_ark_key>
DOUBAO_SPEECH_API_KEY=<your_speech_key>
```

Never commit `.env`, and never paste real keys into chat.

## Initialize A Project

```bash
~/.codex/skills/bettertravel/scripts/bettertravel init --project /path/to/travel-project
```

Add provider keys to the project `.env` file. Never commit it:

```bash
VOLCENGINE_ARK_API_KEY=<your_ark_key>
DOUBAO_SPEECH_API_KEY=<your_speech_key>
```

Check the environment without printing secrets:

```bash
~/.codex/skills/bettertravel/scripts/bettertravel check-env --project /path/to/travel-project
```

## CLI Commands

```bash
scripts/bettertravel init --project PATH
scripts/bettertravel check-env --project PATH
scripts/bettertravel doctor --project PATH
scripts/bettertravel inventory --project PATH
scripts/bettertravel validate --project PATH
scripts/bettertravel fix-draft-paths --draft DRAFT_PATH --project PATH
```

The CLI handles setup, checks, inventory, validation, and draft path repair. Codex still performs the creative understanding and editing decisions.

## Privacy

Do not commit real `.env` files, source media, generated drafts, BGM licenses, or API keys. Use `scripts/secret_store.py` for project-local key lookup and log redaction.
