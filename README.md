# CraftKit

**Professional Craft. Any Agent.**

Universal Agent Toolchain Catalog by MiLab.

面向 AI Agent 的专业工具下载清单与能力索引。独立于 Agent Runtime，不提供编排器、包管理器或常驻服务。

## Start here

- [Machine-readable catalog](catalog.json)
- [Skill selection (230)](skills/inventory.md) · [JSON manifest](skills/manifest.json) · [CSV](skills/manifest.csv)
- [Desktop MCP setup · Unreal Engine, Unity & Blender](docs/editor-mcp.md) · [Agent profile](profiles/editor-mcp.json)
- [Game production checklist · 大型游戏生产管理清单](docs/game-production.md) · [Agent profile](profiles/game-production.json)
- [Pi & Codex compatibility · 扩展、上下文、MCP 与多 Agent 验收](docs/pi-codex.md)
- [Installation guide](docs/installation.md)
- [Selection policy](docs/selection-policy.md)
- [Advanced 3D Game & Graphics profile](docs/advanced-3d-graphics-profile.md) — research-derived tool candidates and capability checks; not installed inventory.

Give this repository to your Agent and ask it to inspect the catalog, select a profile, verify upstream releases and existing dependencies, propose an installation plan, and validate approved changes. Never blindly install every entry.

## 桌面游戏开发

可按项目安装 Unreal Engine、Unity、Blender 及其模型上下文协议（MCP）工具。只做资产时可单独选 Blender。开发游戏时选目标引擎，需要制作资产再加 Blender。原有无头服务器方案保留。

**可直接交给 Agent 的 Unity 项目示例**

> 读取 catalog.json 和 profiles/editor-mcp.json，按 docs/editor-mcp.md 为当前 Unity 项目接入 Unity 和 Blender。复用已有版本，先列出缺失项，检查项目路径与配置冲突。安装后分别验证工具发现、场景读取和 FBX 导入，记录未通过的步骤。

## 大型游戏生产管理清单

[七项能力与选型依据](docs/game-production.md)覆盖项目规范、自动化测试与构建、版本控制、资产命名与预算、持续集成、平台 SDK 和长期上下文索引。v1.5 新增 44 个选型条目，含引擎内置能力、独立工具、平台服务与参考规范。原有 230 项技能保持不变。

> 读取 catalog.json 和 profiles/game-production.json，按现有引擎、版本库和目标平台做差距分析。逐项列出已验证、待验证、缺失和不适用，给出依据、成本前提与最小验证办法。只输出清单，保留项目已有规范和工具。

## Catalog v1.5 (105 entries)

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
| [clangd](https://clangd.llvm.org/installation) | Unpinned | optional |
| [sqlite-fts5](https://www.sqlite.org/fts5.html) | Unpinned | optional |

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
| [github-projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) | Unpinned | optional |
| [editorconfig](https://editorconfig.org/) | Unpinned | optional |
| [git-lfs](https://git-lfs.com/) | Unpinned | optional |
| [github-rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) | Unpinned | optional |
| [github-codeowners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) | Unpinned | optional |
| [perforce-p4](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-perforce-as-source-control-for-unreal-engine) | Unpinned | optional |
| [github-actions](https://docs.github.com/en/actions/get-started/understand-github-actions) | Unpinned | optional |
| [msvc-toolchain](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine) | Unpinned | optional |
| [windows-sdk](https://learn.microsoft.com/en-us/windows/apps/windows-sdk/) | Unpinned | optional |
| [android-toolchain](https://developer.android.com/studio) | Unpinned | optional |
| [apple-xcode](https://developer.apple.com/xcode/system-requirements) | Unpinned | optional |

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
| [unreal-ubt](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-build-tool-in-unreal-engine) | Unpinned | optional |
| [unreal-automation](https://dev.epicgames.com/documentation/en-us/unreal-engine/run-automation-tests-in-unreal-engine) | Unpinned | optional |
| [unreal-functional-testing](https://dev.epicgames.com/documentation/en-us/unreal-engine/functional-testing-in-unreal-engine) | Unpinned | optional |
| [unreal-uat](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine) | Unpinned | optional |
| [unreal-gauntlet](https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-overview-in-unreal-engine) | Unpinned | optional |
| [unity-test-framework](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-command-line.html) | Unpinned | optional |
| [unity-buildplayer](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/BuildPipeline.BuildPlayer.html) | Unpinned | optional |
| [unreal-ofpa](https://dev.epicgames.com/documentation/en-us/unreal-engine/one-file-per-actor-in-unreal-engine) | Unpinned | optional |
| [unreal-game-sync](https://dev.epicgames.com/documentation/unreal-engine/using-precompiled-binaries-in-unreal-game-sync-for-unreal-engine) | Unpinned | optional |
| [unity-version-control](https://docs.unity.com/en-us/unity-version-control/use-smart-locks) | Unpinned | optional |
| [unreal-data-validation](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine) | Unpinned | optional |
| [unreal-asset-manager](https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-management-in-unreal-engine) | Unpinned | optional |
| [unreal-reference-viewer](https://dev.epicgames.com/documentation/unreal-engine/reference-viewer-in-unreal-engine) | Unpinned | optional |
| [unreal-insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine) | Unpinned | optional |
| [unity-project-auditor](https://docs.unity3d.com/Packages/com.unity.project-auditor@1.0/manual/index.html) | Unpinned | optional |
| [unreal-buildgraph](https://dev.epicgames.com/documentation/unreal-engine/buildgraph-for-unreal-engine) | Unpinned | optional |
| [unreal-horde](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-tutorial-for-unreal-engine) | Unpinned | optional |
| [unreal-ddc](https://dev.epicgames.com/documentation/unreal-engine/using-derived-data-cache-in-unreal-engine) | Unpinned | optional |
| [unreal-uba](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-unreal-build-accelerator-and-remote-compilation-tutorial-for-unreal-engine) | Unpinned | optional |
| [unity-build-automation](https://docs.unity.com/en-us/build-automation) | Unpinned | optional |
| [unreal-turnkey](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-turnkey-commandline-for-unreal-engine) | Unpinned | optional |
| [unreal-linux-toolchain](https://dev.epicgames.com/documentation/unreal-engine/linux-development-requirements-for-unreal-engine) | Unpinned | optional |
| [unity-platform-modules](https://docs.unity.com/en-us/hub/install-editors) | Unpinned | optional |
| [unreal-asset-registry](https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-registry-in-unreal-engine) | Unpinned | optional |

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
| [kitsu](https://kitsu.cg-wire.com/) | Unpinned | optional |
| [ayon](https://help.ayon.app/en/articles/2228078-working-with-unreal-in-ayon) | Unpinned | optional |

### reference

| Tool | Observed version | Selection |
|---|---|---|
| [dreamuv](https://github.com/leukbaars/DreamUV) | Unpinned | reference |
| [codex-gamedev-harness](https://github.com/ddalkakgames/codex-gamedev-harness) | Unpinned | reference |
| [madr](https://github.com/adr/madr) | Unpinned | reference |
| [unreal-coding-standard](https://dev.epicgames.com/documentation/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine) | Unpinned | reference |
| [unreal-asset-naming](https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects) | Unpinned | reference |
| [console-access](https://dev.epicgames.com/documentation/unreal-engine/xbox-development-in-unreal-engine) | Unpinned | reference |
| [git-log](https://git-scm.com/docs/git-log) | Unpinned | reference |

## Baseline

Operator-reported: 228 registered skills, zero broken links, 38 healthy checks, zero genuine failures. These are historical installation observations, not a promise of compatibility or a reproducible lockfile. Catalog v1.5 lists 230 selectable skills across nine pinned repositories. The two additional Blender export skills are optional. The historical registration count remains 228. The published Ren'Py skill is separate from its SDK. Other upstream paths and dependencies remain subject to verification. Model provider configuration is separate.

## Boundaries

CraftKit supplies tools and skills. [Craftbase](https://github.com/MiLab-Bit/Craftbase) owns production contracts and client adaptation. [LordsHarness](https://github.com/MiLab-Bit/LordsHarness) owns game production specialization. Third-party projects retain their own licenses. No third-party code is redistributed here.
