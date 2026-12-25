# CraftKit

**Professional Craft. Any Agent.**

Universal Agent Toolchain Catalog by MiLab · AI 原生专业生产工具链

[English](#english) · [简体中文](#简体中文) · [Full inventory / 完整清单](#07-tool-inventory--具体清单--v15-105-entries)

## English

### 01. Purpose

CraftKit equips agents with discoverable professional tools, domain skills and production references for product engineering, cloud operations, software engineering, game development and digital content creation. It is a runtime-independent catalog, not an orchestrator, package manager or background service.

The objective is to enable agents to select real production tools, operate within project constraints and deliver verifiable artifacts rather than rely on text generation alone. Prefer lightweight command-line and headless workflows; introduce desktop editors and platform dependencies only when the project requires them.

**Runtime profiles:** Pi and DSH use [Product & Engineering](profiles/product-engineering.json); Codex uses [Game & 3D Production](profiles/game-production.json). Shared engineering tools are reused; cloud operations, product skills and language quality tools are selected on demand. The product profile is a research candidate inventory, not a verified installation list.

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

This is a reference workflow for the consuming agent, not an execution engine implemented by CraftKit. Project governance belongs to [Craftbase](https://github.com/MiLab-Bit/Craftbase); the following are capability selection concerns: version control, asset naming and budgets, automated tests, continuous integration (CI), platform software development kits (SDKs), and persistent context indexing.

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

CraftKit 是 MiLab 面向编程智能体的专业工具目录、领域技能库与生产规范索引，服务于产品工程、云平台运维、软件工程、游戏研发和数字内容生产。独立于 Agent Runtime（智能体运行时），不提供编排器、包管理器或常驻服务。

目标是让 Agent 调用真实生产工具，在项目约束下交付可验证的成果，而非仅依赖文本生成。优先使用轻量、命令行和无头工具；桌面编辑器及平台依赖按项目需要引入。

**运行时配置：** Pi 与 DSH 使用[产品与工程](profiles/product-engineering.json)，Codex 使用[游戏与三维生产](profiles/game-production.json)。共享基础工程工具，按需选择云运维、产品技能与语言质量工具。产品配置为研究候选目录，非已验收安装清单。

### 02. 管线设计

项目需求与验收标准 → Agent 与上下文发现 → 工具目录与配置方案选型 → 环境及依赖审计 → 经授权的安装与配置 → 工程、引擎及资产生产 → 测试、验证与构建 → 交付及证据 → 项目知识沉淀。验证失败则回到生产阶段修复并复验。

该管线是供 Agent 执行的参考工作流，并非 CraftKit 内置的执行引擎。项目治理归属 [Craftbase](https://github.com/MiLab-Bit/Craftbase)；版本控制、资产命名与预算、自动化测试、持续集成（CI）、平台 SDK 及上下文索引在此仅作为能力选型事项。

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

## Capability query / 能力查询

```bash
python3 scripts/capabilities.py search context
python3 scripts/capabilities.py resolve ripgrep ast-grep
```

Read-only JSON output with catalog SHA-256. Exact-ID selection deduplicates requests and rejects the known overlapping Context Mode/RTK hook pair. Local availability, dependency resolution and installation are not verified by this command.

只读 JSON 输出包含目录哈希。精确 ID 选型支持去重，并拒绝已知的 Context Mode/RTK 重叠钩子组合。尚不验证本地可用性、完整依赖解析或安装状态。

### Selection snapshots / 选型快照

```bash
python3 scripts/environment_lock.py lock ripgrep ast-grep > selection.json
python3 scripts/environment_lock.py verify selection.json
```

Dependency resolution follows declared requires and conflicts, rejects cycles and missing references, and emits dependencies first. The snapshot detects catalog drift, not installed binary versions or package integrity. Catalog dependency metadata is still incomplete.

依赖解析按已声明的 requires 和 conflicts 执行，检测循环及缺失依赖。快照用于检测目录漂移，不代表已安装环境锁定；正式目录依赖元数据仍需完善。

## 06. Resources / 资源入口

**Inventory maturity / 目录成熟度:** The generated catalog and skill manifest are maintained inventories, not universal installation guarantees. Product engineering, token efficiency and reliability research are separate candidate profiles; their entries are not added to the formal counts until deduplicated and reviewed.

生成目录与技能清单属于维护中的正式目录，并非通用安装保证。产品工程、Token 效率及生产可靠性研究属于独立候选配置，去重及审核前不计入正式数量。

| Profile / 配置 | Intended use / 用途 |
|---|---|
| Product & Engineering | Pi / DSH: product, cloud, language and business tooling / 产品、云、语言及业务工具 |
| Game & 3D | Codex: engines, assets and game production / 引擎、资产及游戏生产 |
| Shared foundation | All compatible clients: retrieval, security, efficiency, reliability / 检索、安全、效率、可靠性 |


| Resource / 资源 | Link / 入口 |
|---|---|
| Machine-readable catalog / 机器可读目录 | [catalog.json](catalog.json) |
| Skills / 技能清单 | [Inventory](skills/inventory.md) · [JSON](skills/manifest.json) · [CSV](skills/manifest.csv) |
| Desktop editor MCP / 桌面编辑器接入 | [Guide](docs/editor-mcp.md) · [Profile](profiles/editor-mcp.json) |
| Token efficiency / Token 效率 | [Research guide](docs/token-efficiency-profile.md) |
| Agent production reliability / Agent 生产可靠性 | [Guide](docs/agent-production-reliability.md) · [Profile](profiles/agent-production-reliability.json) |
| Product & Engineering / 产品与工程 | [Guide](docs/product-engineering-profile.md) · [Profile](profiles/product-engineering.json) |
| Game production / 大型游戏生产管理 | [Guide](docs/game-production.md) · [Profile](profiles/game-production.json) |
| Pi & Codex compatibility / 兼容性 | [Guide](docs/pi-codex.md) |
| Installation / 安装 | [Guide](docs/installation.md) |
| Selection / 选型策略 | [Policy](docs/selection-policy.md) |
| Advanced 3D graphics / 高级三维图形 | [Research profile](docs/advanced-3d-graphics-profile.md) — candidates, not installed inventory / 研究候选，非安装清单 |
| Version sources / 版本来源 | [scripts/pin-sources.json](scripts/pin-sources.json) — resolvers per entry, and the reason each manual pin cannot be read from an endpoint / 逐条解析器，以及无法自动取版的条目为何如此 |

### Maintenance / 维护

| Command / 命令 | What it does / 作用 |
|---|---|
| `python3 scripts/craftkit.py check` | Offline gate: schema, unique IDs, stale generated tables, dead anchors, EN/ZH structure parity / 离线校验：目录结构、ID 唯一性、生成表是否过期、失效锚点、中英结构对齐 |
| `python3 scripts/craftkit.py links` | Probe every upstream URL; hosts in `scripts/link-allowlist.json` are reported as ALLOW, never as OK / 探测全部上游链接，白名单站点只记 ALLOW，不算通过 |
| `python3 scripts/craftkit.py pins` | Compare pins with upstream versions; `--write` rewrites only npm, PyPI and release-tag values, apt and engine entries stay for human review / 对比上游版本，`--write` 只写回 npm、PyPI 与发布标签可判定的条目 |
| `python3 scripts/craftkit.py build` | Regenerate the inventory table below and `skills/inventory.md` from the JSON files / 从 JSON 重新生成清单表与技能清单 |
| `python3 -m unittest discover -s tests` | 27 self-tests: the checker must reject duplicate IDs, unknown status, stale tables, dead anchors, EN/ZH mismatches, real 404s and writes to manual pins / 27 个自测：必须拦下重复 ID、未知状态、过期表、失效锚点、中英不一致、真实 404 以及对人工条目的写回 |
| `python3 -m coverage run --source=scripts -m unittest discover -s tests && python3 -m coverage report` | Coverage gate, currently 78% with a 75% floor in CI / 覆盖率门禁，当前 78%，CI 要求不低于 75% |

标准库实现，无第三方依赖。`check` 在每次推送与 PR 时运行；`links` 每周、`pins` 每月运行，结果写入 workflow summary。

## 07. Tool Inventory / 具体清单 — v1.5 (105 entries)

<!-- catalog-table:begin -->
<!-- 由 scripts/craftkit.py build 从 catalog.json 生成，请勿手改 / generated from catalog.json by scripts/craftkit.py build, do not edit by hand -->

### agent

| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|---|
| [codex](https://github.com/openai/codex) | 编码智能体 | 0.180.0 | optional |

### context

| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|---|
| [context-mode](https://github.com/mksglu/context-mode) | 上下文压缩 | 2.2.24 | recommended |
| [rtk](https://github.com/rtk-ai/rtk) | 输出压缩器 | 1.4.0 | standby |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 代码库记忆 | 0.13.0 | recommended |
| [ccusage](https://github.com/ryoppippi/ccusage) | 用量统计 | 20.1.4 | standby |
| [clangd](https://clangd.llvm.org/installation) | C/C++ 语言服务 | 23.1.8 | optional |
| [sqlite-fts5](https://www.sqlite.org/fts5.html) | 全文检索 | Unpinned | optional |

### engineering

| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep) | 文本搜索 | 14.1.0 | recommended |
| [fd](https://github.com/sharkdp/fd) | 文件查找 | 9.0.0 | recommended |
| [universal-ctags](https://github.com/universal-ctags/ctags) | 标签索引 | 5.9.0 | recommended |
| [aria2](https://github.com/aria2/aria2) | 多线程下载 | 1.37.0 | recommended |
| [ast-grep](https://github.com/ast-grep/ast-grep) | 结构化搜索 | 0.51.4 | recommended |
| [difftastic](https://github.com/Wilfred/difftastic) | 语法差异 | 0.72.0 | recommended |
| [gitleaks](https://github.com/gitleaks/gitleaks) | 密钥扫描 | 8.30.1 | recommended |
| [uv](https://github.com/astral-sh/uv) | Python 包管理 | 0.14.0 | recommended |
| [jq](https://github.com/jqlang/jq) | JSON 处理 | Unpinned | recommended |
| [ruff](https://github.com/astral-sh/ruff) | Python 检查 | 0.17.8 | recommended |
| [shellcheck](https://github.com/koalaman/shellcheck) | Shell 检查 | 0.9.0 | recommended |
| [shfmt](https://github.com/mvdan/sh) | Shell 格式化 | 3.8.0 | recommended |
| [just](https://github.com/casey/just) | 任务运行 | 1.21.0 | recommended |
| [lnav](https://github.com/tstack/lnav) | 日志查看 | 0.11.2 | recommended |
| [actionlint](https://github.com/rhysd/actionlint) | Actions 检查 | 1.7.12 | recommended |
| [hadolint](https://github.com/hadolint/hadolint) | 镜像检查 | 2.17.0 | recommended |
| [hurl](https://github.com/Orange-OpenSource/hurl) | HTTP 测试 | 8.1.0 | recommended |
| [oha](https://github.com/hatoo/oha) | 压力测试 | 1.17.0 | recommended |
| [osv-scanner](https://github.com/google/osv-scanner) | 漏洞扫描 | 2.8.1 | recommended |
| [github-projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) | 项目看板 | Unpinned | optional |
| [editorconfig](https://editorconfig.org/) | 编辑器配置 | Unpinned | optional |
| [git-lfs](https://git-lfs.com/) | 大文件存储 | 3.8.1 | optional |
| [github-rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) | 分支规则集 | Unpinned | optional |
| [github-codeowners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) | 代码归属 | Unpinned | optional |
| [perforce-p4](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-perforce-as-source-control-for-unreal-engine) | Perforce 版本库 | Unpinned | optional |
| [github-actions](https://docs.github.com/en/actions/get-started/understand-github-actions) | GitHub 流水线 | Unpinned | optional |
| [msvc-toolchain](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine) | MSVC 工具链 | Unpinned | optional |
| [windows-sdk](https://learn.microsoft.com/en-us/windows/apps/windows-sdk/) | Windows SDK | Unpinned | optional |
| [android-toolchain](https://developer.android.com/studio) | Android 工具链 | Unpinned | optional |
| [apple-xcode](https://developer.apple.com/xcode/system-requirements) | Apple Xcode | Unpinned | optional |

### skills

| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|---|
| [mattpocock-skills](https://github.com/mattpocock/skills) | 工程技能集 | Unpinned | recommended |
| [frontend-design](https://github.com/anthropics/skills) | 前端设计 | Unpinned | recommended |

### game

| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|---|
| [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 游戏开发技能 | Unpinned | optional |
| [godogen](https://github.com/htdt/godogen) | 关卡生成 | 07eaa1d | optional |
| [gameSkills](https://github.com/lpf513/gameSkills) | 游戏技能集 | Unpinned | optional |
| [unreal-engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/install-unreal-engine) | 虚幻引擎 | Unpinned | optional |
| [unreal-mcp](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor) | 虚幻 MCP | Unpinned | optional |
| [unity-editor](https://unity.com/download) | Unity 编辑器 | Unpinned | optional |
| [unity-cli](https://docs.unity.com/en-us/unity-cli/use-unity-cli) | Unity 命令行 | Unpinned | optional |
| [unity-pipeline](https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package) | Unity 管线包 | Unpinned | optional |
| [unity-mcp](https://docs.unity.com/en-us/unity-cli/replace-mcp-server-unity-cli) | Unity MCP | Unpinned | optional |
| [godot](https://github.com/godotengine/godot) | Godot 引擎 | 4.8-stable | optional |
| [three](https://github.com/mrdoob/three.js) | three.js 渲染 | 0.188.0 | optional |
| [rapier](https://github.com/dimforge/rapier.js) | Rapier 物理 | 0.21.0 | optional |
| [renpy](https://www.renpy.org/) | Ren'Py 引擎 | 8.6.2 | optional |
| renpy-skill (`internal`) | Ren'Py 技能 | Unpinned | optional |
| [terrain3d](https://github.com/TokisanGames/Terrain3D) | 地形插件 | Unpinned | optional |
| [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) | 骨骼动画 | Unpinned | optional |
| [three-quarks](https://github.com/Alchemist0823/three.quarks) | 粒子系统 | 0.18.0 | optional |
| [unreal-ubt](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-build-tool-in-unreal-engine) | 虚幻构建工具 | Unpinned | optional |
| [unreal-automation](https://dev.epicgames.com/documentation/en-us/unreal-engine/run-automation-tests-in-unreal-engine) | 虚幻自动化测试 | Unpinned | optional |
| [unreal-functional-testing](https://dev.epicgames.com/documentation/en-us/unreal-engine/functional-testing-in-unreal-engine) | 虚幻功能测试 | Unpinned | optional |
| [unreal-uat](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine) | 虚幻打包部署 | Unpinned | optional |
| [unreal-gauntlet](https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-overview-in-unreal-engine) | 虚幻设备测试 | Unpinned | optional |
| [unity-test-framework](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-command-line.html) | Unity 测试框架 | 1.4.6 | optional |
| [unity-buildplayer](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/BuildPipeline.BuildPlayer.html) | Unity 构建 | Unpinned | optional |
| [unreal-ofpa](https://dev.epicgames.com/documentation/en-us/unreal-engine/one-file-per-actor-in-unreal-engine) | 关卡分文件存储 | Unpinned | optional |
| [unreal-game-sync](https://dev.epicgames.com/documentation/unreal-engine/using-precompiled-binaries-in-unreal-game-sync-for-unreal-engine) | 预编译同步 | Unpinned | optional |
| [unity-version-control](https://docs.unity.com/en-us/unity-version-control/use-smart-locks) | Unity 版本控制 | Unpinned | optional |
| [unreal-data-validation](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine) | 数据校验 | Unpinned | optional |
| [unreal-asset-manager](https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-management-in-unreal-engine) | 资产管理 | Unpinned | optional |
| [unreal-reference-viewer](https://dev.epicgames.com/documentation/unreal-engine/reference-viewer-in-unreal-engine) | 引用查看 | Unpinned | optional |
| [unreal-insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine) | 性能剖析 | Unpinned | optional |
| [unity-project-auditor](https://docs.unity3d.com/Packages/com.unity.project-auditor@1.0/manual/index.html) | 项目审计 | 3.2.0 | optional |
| [unreal-buildgraph](https://dev.epicgames.com/documentation/unreal-engine/buildgraph-for-unreal-engine) | 构建图 | Unpinned | optional |
| [unreal-horde](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-tutorial-for-unreal-engine) | 构建调度 | Unpinned | optional |
| [unreal-ddc](https://dev.epicgames.com/documentation/unreal-engine/using-derived-data-cache-in-unreal-engine) | 派生数据缓存 | Unpinned | optional |
| [unreal-uba](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-unreal-build-accelerator-and-remote-compilation-tutorial-for-unreal-engine) | 远程编译加速 | Unpinned | optional |
| [unity-build-automation](https://docs.unity.com/en-us/build-automation) | Unity 云构建 | Unpinned | optional |
| [unreal-turnkey](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-turnkey-commandline-for-unreal-engine) | 一键打包 | Unpinned | optional |
| [unreal-linux-toolchain](https://dev.epicgames.com/documentation/unreal-engine/linux-development-requirements-for-unreal-engine) | 虚幻 Linux 工具链 | Unpinned | optional |
| [unity-platform-modules](https://docs.unity.com/en-us/hub/install-editors) | Unity 平台模块 | Unpinned | optional |
| [unreal-asset-registry](https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-registry-in-unreal-engine) | 资产注册表 | Unpinned | optional |

### art

| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|---|
| [blender-skills](https://github.com/arjun988/blender-skills) | Blender 技能集 | Unpinned | optional |
| [blender-game-skills](https://github.com/majidmanzarpour/blender-game-skills) | Blender 游戏技能 | Unpinned | optional |
| [blender](https://www.blender.org/download/) | Blender 建模 | 4.5.16 | optional |
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Blender MCP | 2.7.0 | optional |
| [ffmpeg](https://github.com/FFmpeg/FFmpeg) | 音视频转码 | 6.1.1 | optional |
| [imagemagick](https://github.com/ImageMagick/ImageMagick) | 图像处理 | 6.9.12 | optional |
| [sox](https://github.com/chirlu/sox) | 音频处理 | 14.4.2 | optional |
| [assimp](https://github.com/assimp/assimp) | 模型导入 | 5.3.1 | optional |
| [gltf-transform](https://github.com/donmccurdy/glTF-Transform) | glTF 处理 | 4.5.1 | optional |
| [inkscape](https://github.com/inkscape/inkscape) | 矢量绘图 | 1.2.2 | optional |
| [effekseer](https://github.com/effekseer/Effekseer) | 粒子特效 | Unpinned | optional |
| [material-maker](https://github.com/RodZill4/material-maker) | 材质生成 | Unpinned | optional |
| [krita](https://github.com/KDE/krita) | 数字绘画 | Unpinned | optional |
| [libresprite](https://github.com/LibreSprite/LibreSprite) | 像素画 | 1.3 | optional |
| [gltf-validator](https://github.com/KhronosGroup/glTF-Validator) | glTF 校验 | 2.0.0-dev.3.10 | optional |
| [polyhaven-api](https://github.com/Poly-Haven/Public-API) | 素材库接口 | Unpinned | reference |
| [kitsu](https://kitsu.cg-wire.com/) | 美术审片 | Unpinned | optional |
| [ayon](https://help.ayon.app/en/articles/2228078-working-with-unreal-in-ayon) | 生产管线 | Unpinned | optional |

### reference

| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|---|
| [dreamuv](https://github.com/leukbaars/DreamUV) | UV 展开 | Unpinned | reference |
| [codex-gamedev-harness](https://github.com/ddalkakgames/codex-gamedev-harness) | 游戏开发脚手架 | Unpinned | reference |
| [madr](https://github.com/adr/madr) | 架构决策记录 | Unpinned | reference |
| [unreal-coding-standard](https://dev.epicgames.com/documentation/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine) | 虚幻编码规范 | Unpinned | reference |
| [unreal-asset-naming](https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects) | 资产命名规范 | Unpinned | reference |
| [console-access](https://dev.epicgames.com/documentation/unreal-engine/xbox-development-in-unreal-engine) | 主机开发权限 | Unpinned | reference |
| [git-log](https://git-scm.com/docs/git-log) | Git 历史查询 | Unpinned | reference |

<!-- catalog-table:end -->


## Baseline / 验证基线

Operator-reported: 228 registered skills, zero broken links, 38 healthy checks, zero genuine failures. These are historical installation observations, not a promise of compatibility or a reproducible lockfile. Catalog v1.5 lists 230 selectable skills across nine pinned repositories. The two additional Blender export skills are optional. The historical registration count remains 228. The published Ren'Py skill is separate from its SDK. Other upstream paths and dependencies remain subject to verification. Model provider configuration is separate.

历史操作者报告：228 项已注册技能、零失效链接、38 项健康检查、零实际失败。上述为历史观察，不代表当前环境或所有平台均已验证。v1.5 包含 230 项可选技能，其中新增两项 Blender 导出技能为可选项；Ren'Py 技能与 SDK 独立。模型供应商配置另行管理。

## Boundaries / 项目边界

CraftKit owns tool and skill metadata, upstream pins, installation guidance and capability smoke checks. [Craftbase](https://github.com/MiLab-Bit/Craftbase) owns project contracts, state, permissions, acceptance evidence and client adaptation; it consumes pinned catalog references without copying the registry. LordsHarness (internal repository, not yet public) owns game production specialization. Third-party projects retain their own licenses. No third-party code is redistributed here.

CraftKit 负责工具与技能元数据、上游版本、安装指南和能力冒烟检查；[Craftbase](https://github.com/MiLab-Bit/Craftbase) 负责项目契约、状态、权限、验收证据及客户端适配，引用固定版本目录而不复制注册表；LordsHarness（内部仓库，暂未公开）负责游戏生产专项能力。第三方项目保留原有许可证，本仓库不重新分发第三方代码。

## License / 许可证

MIT — see [LICENSE](LICENSE). Third-party tools and skills referenced here keep their own licenses; this repository redistributes none of their code.

MIT 许可证，见 [LICENSE](LICENSE)。目录与清单中引用的第三方工具和技能各自保留原有许可证，本仓库不重新分发其代码。
