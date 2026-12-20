# CraftKit

**Professional Craft. Any Agent.**

Universal Agent Toolchain Catalog by MiLab.

面向 AI Agent 的专业工具下载清单与能力索引。独立于 Agent Runtime，不提供编排器、包管理器或常驻服务。

## Start here

- [Machine-readable catalog](catalog.json)
- [Skill selection (230)](skills/inventory.md) · [JSON manifest](skills/manifest.json) · [CSV](skills/manifest.csv)
- [Desktop MCP setup · Unreal Engine, Unity & Blender](docs/editor-mcp.md) · [Agent profile](profiles/editor-mcp.json)
- [Installation guide](docs/installation.md)
- [Selection policy](docs/selection-policy.md)
- [Advanced 3D Game & Graphics profile](docs/advanced-3d-graphics-profile.md) — research-derived tool candidates and capability checks; not installed inventory.

Give this repository to your Agent and ask it to inspect the catalog, select a profile, verify upstream releases and existing dependencies, propose an installation plan, and validate approved changes. Never blindly install every entry.

## 桌面游戏开发

可按项目安装 Unreal Engine、Unity、Blender 及其模型上下文协议（MCP）工具。只做资产时可单独选 Blender。开发游戏时选目标引擎，需要制作资产再加 Blender。原有无头服务器方案保留。

**可直接交给 Agent 的 Unity 项目示例**

> 读取 catalog.json 和 profiles/editor-mcp.json，按 docs/editor-mcp.md 为当前 Unity 项目接入 Unity 和 Blender。复用已有版本，先列出缺失项，检查项目路径与配置冲突。安装后分别验证工具发现、场景读取和 FBX 导入，记录未通过的步骤。

## Catalog v1.4 (61 entries)

### agent

| Tool | Observed version | Selection |
|---|---|---|
| [codex](https://github.com/openai/codex) | 0.178.0 | optional |

### context

| Tool | Observed version | Selection |
|---|---|---|
| [context-mode](https://github.com/mksglu/context-mode) | 2.2.20 | recommended |
| [rtk](https://github.com/rtk-ai/rtk) | 1.3.0 | standby |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 0.13.0 | recommended |
| [ccusage](https://github.com/ryoppippi/ccusage) | 20.1.3 | standby |

### engineering

| Tool | Observed version | Selection |
|---|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep) | 14.1.0 | recommended |
| [fd](https://github.com/sharkdp/fd) | 9.0.0 | recommended |
| [universal-ctags](https://github.com/universal-ctags/ctags) | 5.9.0 | recommended |
| [aria2](https://github.com/aria2/aria2) | 1.37.0 | recommended |
| [ast-grep](https://github.com/ast-grep/ast-grep) | 0.51.4 | recommended |
| [difftastic](https://github.com/Wilfred/difftastic) | 0.72.0 | recommended |
| [gitleaks](https://github.com/gitleaks/gitleaks) | 8.30.1 | recommended |
| [uv](https://github.com/astral-sh/uv) | 0.13.15 | recommended |
| [jq](https://github.com/jqlang/jq) | Unpinned | recommended |
| [ruff](https://github.com/astral-sh/ruff) | Unpinned | recommended |
| [shellcheck](https://github.com/koalaman/shellcheck) | 0.9.0 | recommended |
| [shfmt](https://github.com/mvdan/sh) | 3.8.0 | recommended |
| [just](https://github.com/casey/just) | 1.21.0 | recommended |
| [lnav](https://github.com/tstack/lnav) | 0.11.2 | recommended |
| [actionlint](https://github.com/rhysd/actionlint) | 1.7.12 | recommended |
| [hadolint](https://github.com/hadolint/hadolint) | 2.16.1 | recommended |
| [hurl](https://github.com/Orange-OpenSource/hurl) | 8.1.0 | recommended |
| [oha](https://github.com/hatoo/oha) | 1.17.0 | recommended |
| [osv-scanner](https://github.com/google/osv-scanner) | 2.7.1 | recommended |

### skills

| Tool | Observed version | Selection |
|---|---|---|
| [mattpocock-skills](https://github.com/mattpocock/skills) | Unpinned | recommended |
| [frontend-design](https://github.com/anthropics/skills) | Unpinned | recommended |

### game

| Tool | Observed version | Selection |
|---|---|---|
| [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Unpinned | optional |
| [godogen](https://github.com/htdt/godogen) | 07eaa1d | optional |
| [gameSkills](https://github.com/lpf513/gameSkills) | Unpinned | optional |
| [unreal-engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/install-unreal-engine) | Unpinned | optional |
| [unreal-mcp](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor) | Unpinned | optional |
| [unity-editor](https://unity.com/download) | Unpinned | optional |
| [unity-cli](https://docs.unity.com/en-us/unity-cli/use-unity-cli) | Unpinned | optional |
| [unity-pipeline](https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package) | Unpinned | optional |
| [unity-mcp](https://docs.unity.com/en-us/unity-cli/replace-mcp-server-unity-cli) | Unpinned | optional |
| [godot](https://github.com/godotengine/godot) | 4.8-stable | optional |
| [three](https://github.com/mrdoob/three.js) | 0.187.0 | optional |
| [rapier](https://github.com/dimforge/rapier.js) | 0.21.0 | optional |
| [renpy](https://www.renpy.org/) | 8.6.2 | optional |
| [renpy-skill](https://github.com/MiLab-Bit/renpy) | Pinned commit | optional |
| [terrain3d](https://github.com/TokisanGames/Terrain3D) | Unpinned | optional |
| [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) | Unpinned | optional |
| [three.quarks](https://github.com/Alchemist0823/three.quarks) | Unpinned | optional |

### art

| Tool | Observed version | Selection |
|---|---|---|
| [blender-skills](https://github.com/arjun988/blender-skills) | Unpinned | optional |
| [blender-game-skills](https://github.com/majidmanzarpour/blender-game-skills) | Unpinned | optional |
| [blender](https://www.blender.org/download/) | 4.5.16 | optional |
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | 2.6.6 | optional |
| [ffmpeg](https://github.com/FFmpeg/FFmpeg) | 6.1.1 | optional |
| [imagemagick](https://github.com/ImageMagick/ImageMagick) | 6.9.12 | optional |
| [sox](https://github.com/chirlu/sox) | 14.4.2 | optional |
| [assimp](https://github.com/assimp/assimp) | 5.3.1 | optional |
| [gltf-transform](https://github.com/donmccurdy/glTF-Transform) | 4.5.1 | optional |
| [inkscape](https://github.com/inkscape/inkscape) | 1.2.2 | optional |
| [effekseer](https://github.com/effekseer/Effekseer) | Unpinned | optional |
| [material-maker](https://github.com/RodZill4/material-maker) | Unpinned | optional |
| [krita](https://github.com/KDE/krita) | Unpinned | optional |
| [libresprite](https://github.com/LibreSprite/LibreSprite) | Unpinned | optional |
| [gltf-validator](https://github.com/KhronosGroup/glTF-Validator) | 2.0.0-dev.3.10 | optional |
| [polyhaven-api](https://github.com/Poly-Haven/Public-API) | Unpinned | reference |

### reference

| Tool | Observed version | Selection |
|---|---|---|
| [dreamuv](https://github.com/leukbaars/DreamUV) | Unpinned | reference |
| [codex-gamedev-harness](https://github.com/ddalkakgames/codex-gamedev-harness) | Unpinned | reference |

## Baseline

Operator-reported: 228 registered skills, zero broken links, 38 healthy checks, zero genuine failures. These are historical installation observations, not a promise of compatibility or a reproducible lockfile. Catalog v1.4 lists 230 selectable skills across nine pinned repositories. The two additional Blender export skills are optional. The historical registration count remains 228. The published Ren'Py skill is separate from its SDK. Other upstream paths and dependencies remain subject to verification. Model provider configuration is separate.

## Boundaries

CraftKit supplies tools and skills. [Craftbase](https://github.com/MiLab-Bit/Craftbase) owns production contracts and client adaptation. [LordsHarness](https://github.com/MiLab-Bit/LordsHarness) owns game production specialization. Third-party projects retain their own licenses. No third-party code is redistributed here.
