# CraftKit

**Professional Craft. Any Agent.**

Universal Agent Toolchain Catalog by MiLab · AI 原生专业生产工具链

[English](#english) · [简体中文](#简体中文) · [Full inventory / 完整清单](#07-tool-inventory--具体清单--v15-105-entries)

## English

### 01. Purpose

CraftKit equips coding agents with discoverable professional tools, domain skills and production references for software engineering, game development and digital content creation. It is a runtime-independent catalog, not an orchestrator, package manager or background service.

The objective is to enable agents to select real production tools, operate within project constraints and deliver verifiable artifacts rather than rely on text generation alone. Prefer lightweight command-line and headless workflows; introduce desktop editors and platform dependencies only when the project requires them.

### 02. Pipeline Architecture

```mermaid
flowchart TD
    A[Project requirements and acceptance criteria] --> B[Agent and context discovery]
    B --> C[Catalog and profile selection]
    C --> D[Dependency and environment audit]
    D --> E[Approved installation and configuration]
    E --> F[Engineering / engine / asset production]
    F --> G[Testing, validation and build]
    G --> H[Delivery and evidence]
    G -->|Failure| F
    H --> I[Versioned project knowledge]
    I --> B
```

This is a reference workflow for the consuming agent, not an execution engine implemented by CraftKit. Project governance spans every stage: version control, asset naming and budgets, automated tests, continuous integration (CI), platform software development kits (SDKs), and persistent context indexing.

### 03. Tool Modules

| Module | Responsibility | Representative tools |
|---|---|---|
| Agent | Runtime entry and compatibility | Codex; Pi compatibility guidance |
| Context | Retrieval, indexing and output efficiency | Context Mode, RTK, Codebase Memory MCP, clangd |
| Engineering | Search, editing, security, automation and diagnostics | ripgrep, ast-grep, difftastic, gitleaks, just, Hurl |
| Skills | Reusable domain procedures | General engineering, frontend, game and Blender skills |
| Game | Engine integration, gameplay, testing and packaging | Unreal Engine, Unity, Godot, three.js, Ren'Py |
| Art | Asset creation, conversion and validation | Blender, FFmpeg, ImageMagick, Assimp, glTF Transform |
| Reference | Production standards and architectural guidance | MADR, engine coding and asset naming standards |

Model Context Protocol (MCP) connects compatible agents to editor capabilities. Choose Unreal or Unity for the target project, add Blender for asset work, or retain a headless workflow when sufficient.

### 04. Tool Inventory

The shared [complete inventory](#07-tool-inventory--具体清单--v15-105-entries) contains upstream links, observed versions and selection labels for 105 catalog entries. The skill inventory contains 230 selectable skills across nine pinned repositories. Observed versions are not a universal lockfile. Both tables are generated from `catalog.json` and `skills/manifest.json` by `scripts/craftkit.py build`; edit the JSON, never the table.

### 05. Getting Started

```bash
git clone https://github.com/MiLab-Bit/CraftKit.git
cd CraftKit
```

Give the repository to your agent. Read the machine-readable catalog and the relevant profile, audit the existing environment, verify upstream requirements, propose a minimal installation plan, obtain approval, then validate the selected capabilities. Do not install the entire catalog indiscriminately.

Example agent prompt:

> Read catalog.json, profiles/editor-mcp.json and docs/editor-mcp.md. For the current Unity project, select Unity and Blender integrations. Reuse existing versions, identify missing dependencies and configuration conflicts, and validate tool discovery, scene reading and FBX import after approved changes. Report failures and evidence.

For a large game project, read profiles/game-production.json and docs/game-production.md. Classify each capability as verified, pending verification, missing or not applicable. Preserve existing project standards and report costs, prerequisites and minimal validation steps before changing anything.

## 简体中文

### 01. 项目目的

CraftKit 是 MiLab 面向编程智能体的专业工具目录、领域技能库与生产规范索引，服务于软件工程、游戏研发和数字内容生产。独立于 Agent Runtime（智能体运行时），不提供编排器、包管理器或常驻服务。

目标是让 Agent 调用真实生产工具，在项目约束下交付可验证的成果，而非仅依赖文本生成。优先使用轻量、命令行和无头工具；桌面编辑器及平台依赖按项目需要引入。

### 02. 管线设计

项目需求与验收标准 → Agent 与上下文发现 → 工具目录与配置方案选型 → 环境及依赖审计 → 经授权的安装与配置 → 工程、引擎及资产生产 → 测试、验证与构建 → 交付及证据 → 项目知识沉淀。验证失败则回到生产阶段修复并复验。

该管线是供 Agent 执行的参考工作流，并非 CraftKit 内置的执行引擎。项目规范、版本控制、资产命名与预算、自动化测试、持续集成（CI）、平台软件开发工具包（SDK）及长期上下文索引贯穿各阶段。

### 03. 工具模块

| 模块 | 职责 | 代表工具 |
|---|---|---|
| Agent | 运行时入口与兼容性 | Codex、Pi 兼容性指南 |
| Context | 上下文检索、索引与输出效率 | Context Mode、RTK、Codebase Memory MCP、clangd |
| Engineering | 搜索、编辑、安全、自动化及诊断 | ripgrep、ast-grep、difftastic、gitleaks、just、Hurl |
| Skills | 可复用的领域工作流程 | 通用工程、前端、游戏及 Blender 技能 |
| Game | 引擎接入、玩法、测试与打包 | Unreal Engine、Unity、Godot、three.js、Ren'Py |
| Art | 资产制作、转换与验证 | Blender、FFmpeg、ImageMagick、Assimp、glTF Transform |
| Reference | 生产标准与架构参考 | MADR、引擎编码规范及资产命名规范 |

通过模型上下文协议（MCP）连接兼容的 Agent 与编辑器能力。按项目选择 Unreal 或 Unity，需要资产制作时加入 Blender；能够满足需求时保留无头方案。

### 04. 具体清单

下方[完整工具清单](#07-tool-inventory--具体清单--v15-105-entries)保留 105 项目录条目的上游链接、记录版本和选型标签。技能目录包含来自九个固定版本仓库的 230 项可选技能。记录版本不代表通用依赖锁定文件。两张表均由 `scripts/craftkit.py build` 从 `catalog.json` 和 `skills/manifest.json` 生成，请修改 JSON，不要手改表格。

### 05. 使用方式

```bash
git clone https://github.com/MiLab-Bit/CraftKit.git
cd CraftKit
```

将仓库交给 Agent，读取机器可读目录和对应配置方案，审计现有环境，核查上游依赖，提出最小安装计划，经授权后执行并验证。不要无差别安装全部工具。

Unity 项目示例：

> 读取 catalog.json、profiles/editor-mcp.json 和 docs/editor-mcp.md，为当前 Unity 项目选择 Unity 与 Blender 接入方案。复用已有版本，检查缺失依赖和配置冲突，经授权安装后验证工具发现、场景读取和 FBX 导入，报告失败项与证据。

大型游戏项目示例：

> 读取 profiles/game-production.json 和 docs/game-production.md，逐项标记已验证、待验证、缺失及不适用的能力。保留现有项目规范，先报告成本、前提和最小验证方法，再决定是否实施。

## 06. Resources / 资源入口

| Resource / 资源 | Link / 入口 |
|---|---|
| Machine-readable catalog / 机器可读目录 | [catalog.json](catalog.json) |
| Skills / 技能清单 | [Inventory](skills/inventory.md) · [JSON](skills/manifest.json) · [CSV](skills/manifest.csv) |
| Desktop editor MCP / 桌面编辑器接入 | [Guide](docs/editor-mcp.md) · [Profile](profiles/editor-mcp.json) |
| Game production / 大型游戏生产管理 | [Guide](docs/game-production.md) · [Profile](profiles/game-production.json) |
| Pi & Codex compatibility / 兼容性 | [Guide](docs/pi-codex.md) |
| Installation / 安装 | [Guide](docs/installation.md) |
| Selection / 选型策略 | [Policy](docs/selection-policy.md) |
| Advanced 3D graphics / 高级三维图形 | [Research profile](docs/advanced-3d-graphics-profile.md) — candidates, not installed inventory / 研究候选，非安装清单 |

### Maintenance / 维护

| Command / 命令 | What it does / 作用 |
|---|---|
| `python3 scripts/craftkit.py check` | Offline gate: schema, unique IDs, stale generated tables, dead anchors, EN/ZH structure parity / 离线校验：目录结构、ID 唯一性、生成表是否过期、失效锚点、中英结构对齐 |
| `python3 scripts/craftkit.py links` | Probe every upstream URL; hosts in `scripts/link-allowlist.json` are reported as ALLOW, never as OK / 探测全部上游链接，白名单站点只记 ALLOW，不算通过 |
| `python3 scripts/craftkit.py pins` | Compare pins with upstream versions; `--write` rewrites only npm, PyPI and release-tag values, apt and engine entries stay for human review / 对比上游版本，`--write` 只写回 npm、PyPI 与发布标签可判定的条目 |
| `python3 scripts/craftkit.py build` | Regenerate the inventory table below and `skills/inventory.md` from the JSON files / 从 JSON 重新生成清单表与技能清单 |
| `python3 -m unittest discover -s tests` | Self-tests: the checker must reject duplicate IDs, unknown status, stale tables, dead anchors and EN/ZH row mismatches / 自测：校验器必须能拦下重复 ID、未知状态、过期表、失效锚点和中英行数不一致 |

标准库实现，无第三方依赖。`check` 在每次推送与 PR 时运行；`links` 每周、`pins` 每月运行，结果写入 workflow summary。

## 07. Tool Inventory / 具体清单 — v1.5 (105 entries)

<!-- catalog-table:begin -->
<!-- 由 scripts/craftkit.py build 从 catalog.json 生成，请勿手改 / generated from catalog.json by scripts/craftkit.py build, do not edit by hand -->

### agent

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [codex](https://github.com/openai/codex) | 0.180.0 | optional |

### context

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [context-mode](https://github.com/mksglu/context-mode) | 2.2.24 | recommended |
| [rtk](https://github.com/rtk-ai/rtk) | 1.4.0 | standby |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 0.13.0 | recommended |
| [ccusage](https://github.com/ryoppippi/ccusage) | 20.1.4 | standby |
| [clangd](https://clangd.llvm.org/installation) | Unpinned | optional |
| [sqlite-fts5](https://www.sqlite.org/fts5.html) | Unpinned | optional |

### engineering

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep) | 14.1.0 | recommended |
| [fd](https://github.com/sharkdp/fd) | 9.0.0 | recommended |
| [universal-ctags](https://github.com/universal-ctags/ctags) | 5.9.0 | recommended |
| [aria2](https://github.com/aria2/aria2) | 1.37.0 | recommended |
| [ast-grep](https://github.com/ast-grep/ast-grep) | 0.51.4 | recommended |
| [difftastic](https://github.com/Wilfred/difftastic) | 0.72.0 | recommended |
| [gitleaks](https://github.com/gitleaks/gitleaks) | 8.30.1 | recommended |
| [uv](https://github.com/astral-sh/uv) | 0.14.0 | recommended |
| [jq](https://github.com/jqlang/jq) | Unpinned | recommended |
| [ruff](https://github.com/astral-sh/ruff) | 0.17.8 | recommended |
| [shellcheck](https://github.com/koalaman/shellcheck) | 0.9.0 | recommended |
| [shfmt](https://github.com/mvdan/sh) | 3.8.0 | recommended |
| [just](https://github.com/casey/just) | 1.21.0 | recommended |
| [lnav](https://github.com/tstack/lnav) | 0.11.2 | recommended |
| [actionlint](https://github.com/rhysd/actionlint) | 1.7.12 | recommended |
| [hadolint](https://github.com/hadolint/hadolint) | 2.17.0 | recommended |
| [hurl](https://github.com/Orange-OpenSource/hurl) | 8.1.0 | recommended |
| [oha](https://github.com/hatoo/oha) | 1.17.0 | recommended |
| [osv-scanner](https://github.com/google/osv-scanner) | 2.8.1 | recommended |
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

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [mattpocock-skills](https://github.com/mattpocock/skills) | Unpinned | recommended |
| [frontend-design](https://github.com/anthropics/skills) | Unpinned | recommended |

### game

| Tool | Observed version / 记录版本 | Selection / 选型 |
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
| [three](https://github.com/mrdoob/three.js) | 0.188.0 | optional |
| [rapier](https://github.com/dimforge/rapier.js) | 0.21.0 | optional |
| [renpy](https://www.renpy.org/) | 8.6.2 | optional |
| renpy-skill (`internal`) | Unpinned | optional |
| [terrain3d](https://github.com/TokisanGames/Terrain3D) | Unpinned | optional |
| [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) | Unpinned | optional |
| [three-quarks](https://github.com/Alchemist0823/three.quarks) | 0.18.0 | optional |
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

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [blender-skills](https://github.com/arjun988/blender-skills) | Unpinned | optional |
| [blender-game-skills](https://github.com/majidmanzarpour/blender-game-skills) | Unpinned | optional |
| [blender](https://www.blender.org/download/) | 4.5.16 | optional |
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | 2.7.0 | optional |
| [ffmpeg](https://github.com/FFmpeg/FFmpeg) | 6.1.1 | optional |
| [imagemagick](https://github.com/ImageMagick/ImageMagick) | 6.9.12 | optional |
| [sox](https://github.com/chirlu/sox) | 14.4.2 | optional |
| [assimp](https://github.com/assimp/assimp) | 5.3.1 | optional |
| [gltf-transform](https://github.com/donmccurdy/glTF-Transform) | 4.5.1 | optional |
| [inkscape](https://github.com/inkscape/inkscape) | 1.2.2 | optional |
| [effekseer](https://github.com/effekseer/Effekseer) | Unpinned | optional |
| [material-maker](https://github.com/RodZill4/material-maker) | Unpinned | optional |
| [krita](https://github.com/KDE/krita) | Unpinned | optional |
| [libresprite](https://github.com/LibreSprite/LibreSprite) | 1.3 | optional |
| [gltf-validator](https://github.com/KhronosGroup/glTF-Validator) | 2.0.0-dev.3.10 | optional |
| [polyhaven-api](https://github.com/Poly-Haven/Public-API) | Unpinned | reference |
| [kitsu](https://kitsu.cg-wire.com/) | Unpinned | optional |
| [ayon](https://help.ayon.app/en/articles/2228078-working-with-unreal-in-ayon) | Unpinned | optional |

### reference

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [dreamuv](https://github.com/leukbaars/DreamUV) | Unpinned | reference |
| [codex-gamedev-harness](https://github.com/ddalkakgames/codex-gamedev-harness) | Unpinned | reference |
| [madr](https://github.com/adr/madr) | Unpinned | reference |
| [unreal-coding-standard](https://dev.epicgames.com/documentation/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine) | Unpinned | reference |
| [unreal-asset-naming](https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects) | Unpinned | reference |
| [console-access](https://dev.epicgames.com/documentation/unreal-engine/xbox-development-in-unreal-engine) | Unpinned | reference |
| [git-log](https://git-scm.com/docs/git-log) | Unpinned | reference |

<!-- catalog-table:end -->


## Baseline / 验证基线

Operator-reported: 228 registered skills, zero broken links, 38 healthy checks, zero genuine failures. These are historical installation observations, not a promise of compatibility or a reproducible lockfile. Catalog v1.5 lists 230 selectable skills across nine pinned repositories. The two additional Blender export skills are optional. The historical registration count remains 228. The published Ren'Py skill is separate from its SDK. Other upstream paths and dependencies remain subject to verification. Model provider configuration is separate.

历史操作者报告：228 项已注册技能、零失效链接、38 项健康检查、零实际失败。上述为历史观察，不代表当前环境或所有平台均已验证。v1.5 包含 230 项可选技能，其中新增两项 Blender 导出技能为可选项；Ren'Py 技能与 SDK 独立。模型供应商配置另行管理。

## Boundaries / 项目边界

CraftKit supplies tools and skills. Craftbase (internal repository, not yet public) owns production contracts and client adaptation. LordsHarness (internal repository, not yet public) owns game production specialization. Third-party projects retain their own licenses. No third-party code is redistributed here.

CraftKit 提供工具与技能目录；Craftbase（内部仓库，暂未公开）负责生产契约与客户端适配；LordsHarness（内部仓库，暂未公开）负责游戏生产专项能力。第三方项目保留原有许可证，本仓库不重新分发第三方代码。

## License / 许可证

MIT — see [LICENSE](LICENSE). Third-party tools and skills referenced here keep their own licenses; this repository redistributes none of their code.

MIT 许可证，见 [LICENSE](LICENSE)。目录与清单中引用的第三方工具和技能各自保留原有许可证，本仓库不重新分发其代码。
