# 大型游戏生产管理清单

[工具总表](../catalog.json) · [机器可读选型](../profiles/game-production.json) · [桌面 MCP](editor-mcp.md) · [技能清单](../skills/manifest.json)

2026-12-23 核对上游公开资料。表中链接指向官方文档或项目上游，验证方法是建议的项目验收方式。所有新增项均未登记为本机安装，具体版本随项目锁定。服务、插件、内置模块和规范分别列出，避免重复安装。

## 先选一条主路线

| 项目现状 | 优先核对 | 出现具体瓶颈再评估 |
|---|---|---|
| Unreal + GitHub | 项目看板、规则与评审、Git LFS、引擎测试、数据验证、打包、Actions、目标 SDK | 大地图并发看 One File Per Actor，多目标依赖看 BuildGraph，成包联机测试看 Gauntlet |
| Unreal + Perforce | P4 类型映射与独占签出、变更列表、引擎测试、数据验证和打包 | 美术同步预编译版本看 UnrealGameSync，构建队列看 Horde，编译耗时看 UBA，派生数据重复生成看 DDC |
| Unity | 保留现有版本库，检查元数据、测试框架、BuildPlayer、目标模块 | 大资产锁冲突看 Unity Version Control，云构建看 Build Automation，项目静态审计看 Project Auditor |

Blender 可搭配任一路线。已有源文件管理和资产评审工具时优先复用。GitHub Projects 管开发任务，Kitsu 适合美术审片与返修，AYON 管跨工具发布版本。只有在现有工具无法追溯批准版本时才需要增加服务。

**清单判定**按项目和平台分别记录。已验证需附修订、工具版本和可复核结果。仅发现可执行文件或目录标记为待验证。未具备依赖标记为缺失。无对应目标标记为不适用。授权、费用、硬件和存储配额单列。下列每项可用等效工具满足。

## 1. 项目级规范与生产跟踪

| 来源与选项 | 形式 | 选用条件与最小验证 |
|---|---|---|
| [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) | 平台功能 | 用里程碑、负责人、依赖和验收状态管理功能、关卡与缺陷。抽一项需求，能从任务找到变更、构建和验收结论。 |
| [EditorConfig](https://editorconfig.org/) | 项目配置 | 把编码、缩进与换行规则放进版本库。在两种编辑器保存同一源文件，排除纯格式差异。 |
| [MADR](https://github.com/adr/madr) | 参考规范 | 用 Markdown 记录架构决策、备选、理由和替代关系。新决策能回溯被替代的旧决定及相关提交。 |
| [Epic C++ Coding Standard](https://dev.epicgames.com/documentation/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine) | 参考规范 | 建立项目 C++、反射类型、模块与评审约定。抽查新模块的公开接口和依赖方向。 |
| [Kitsu](https://kitsu.cg-wire.com/) | 可选服务 | 美术返修量大时评估。用两个版本的同一资产验证预览、批注、负责人、批准版本与游戏资产 ID 的对应关系。 |

项目中应能定位以下信息，沿用原有命名与存放位置，参照 [Craftbase 项目约定](https://github.com/MiLab-Bit/Craftbase/blob/main/docs/project-contract.md)。

- **目标与验收**　设计基线、不可删减的玩法与关卡、目标平台、验收场景、负责人、变更理由和历史版本。
- **工程规则**　模块依赖方向、插件与引擎版本、目录和命名、资产来源与授权、构建入口、回退路径。
- **进度与交接**　任务编号、所属里程碑、依赖、当前修订、待验证项、阻塞原因和下一步。已有 AGENTS、STATE、PIPELINE、STACK 可直接引用。
- **完成证据**　需求关联变更、构建、试玩记录、缺陷及复验。保留原始通过条件，缩减关卡、降低画质或放宽预算需要单独记录决策。

已有技能可选 `game-design-doc`、`game-dev-arch`、`to-tickets`、`code-review`。

## 2. 自动化测试与构建

| 来源与选项 | 形式 | 选用条件与最小验证 |
|---|---|---|
| [Unreal Build Tool](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-build-tool-in-unreal-engine) | 引擎内置 | 通过项目 Target 和模块规则构建 Editor 与 Game。用干净工作区验证两种目标，保留编译日志。 |
| [Automation Test Framework](https://dev.epicgames.com/documentation/en-us/unreal-engine/run-automation-tests-in-unreal-engine) | 引擎内置 | 执行项目指定套件，检查报告里的用例名、实跑数量、失败和跳过项。空套件不能算通过。 |
| [UE Functional Testing](https://dev.epicgames.com/documentation/en-us/unreal-engine/functional-testing-in-unreal-engine) | 引擎内置 | 给关卡放置功能测试，覆盖出生、交互、胜负和重开。故意破坏一次触发条件，确认能定位到关卡和断言。 |
| [AutomationTool / BuildCookRun](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine) | 引擎内置 | 按目标平台编译、烘焙、暂存和打包。干净目录生成新包，核对启动程序、内容、平台和本次修订。 |
| [Gauntlet](https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-overview-in-unreal-engine) | 引擎内置 | 对已构建游戏进行设备或多进程会话测试。记录客户端、服务端、超时和崩溃，用实际关卡断言判断结果。 |
| [com.unity.test-framework](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-command-line.html) | 项目包 | 按项目锁定兼容版本。分别保留 EditMode、PlayMode 的 NUnit XML，检查实际运行数与失败数。 |
| [Unity BuildPipeline.BuildPlayer](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/BuildPipeline.BuildPlayer.html) | 引擎内置 | 用项目场景清单和目标平台生成 Player。核对 BuildReport、输出目录，再在目标机启动。 |

按层保留证据。先测规则与存档，再测关卡流程和输入，最后测目标机器上的成包。用固定的失败样例证明测试能发现错误。编辑器中通过的规则测试不能覆盖手柄体验、跨关卡加载或实际帧率。

例如竞速项目选一条能触发地形差异的短路线，分别记录车辆抓地、检查点顺序、回退恢复和完赛状态。成包重跑相同路线，回放与关卡设计逐项对照。

另见 [UE 测试结果](https://dev.epicgames.com/documentation/unreal-engine/review-test-results-in-unreal-engine) 和 [Unity 构建报告](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Build.Reporting.BuildReport.html)。

已有技能可选 `tdd`、`qa-review`、`unreal-packaging`、`unity-build-pipeline`。

## 3. 版本控制与协作纪律

| 来源与选项 | 形式 | 选用条件与最小验证 |
|---|---|---|
| [Git Large File Storage](https://git-lfs.com/) | 独立工具 | 按扩展名评估二进制资产跟踪与锁定。第二个工作区重取并核对内容，再验证并发编辑行为及远端额度。 |
| [GitHub Rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) | 平台功能 | 按仓库权限与方案选择保护分支、评审和必需检查。用失败检查验证普通贡献者无法绕过。 |
| [GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) | 项目配置 | 为关卡、资产、引擎插件与构建配置指定评审归属。用样例变更核对匹配人及必需评审设置。 |
| [Perforce P4 / P4V](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-perforce-as-source-control-for-unreal-engine) | 可选服务 | 已有 P4 服务或频繁出现大二进制并发写入时评估。检查 typemap、独占签出、忽略表、变更列表和回退演练。 |
| [One File Per Actor](https://dev.epicgames.com/documentation/en-us/unreal-engine/one-file-per-actor-in-unreal-engine) | 引擎内置 | 多人编辑大地图时评估。两人在同一关卡改不同 Actor，验证提交包含相应外部文件且重开后改动完整。 |
| [UnrealGameSync](https://dev.epicgames.com/documentation/unreal-engine/using-precompiled-binaries-in-unreal-game-sync-for-unreal-engine) | 引擎工具 | P4 团队可按变更列表同步预编译编辑器。验证美术工作站能取得与内容同版的二进制并打开目标地图。 |
| [Unity Version Control](https://docs.unity.com/en-us/unity-version-control/use-smart-locks) | 可选服务 | 使用 Unity 版本控制的团队评估 Smart Locks。跨分支检查同一二进制资产的锁和合入后释放行为。 |

**Git 路线**　先清点大文件、存储额度与锁支持。版本库跟踪源文件、项目配置、依赖锁与必要的导入元数据。按项目排除可重建缓存、临时文件、签名材料。Unity 资产移动时核对对应 .meta 与 GUID。二进制冲突由资产负责人处理，禁止静默覆盖。历史迁移另行评估。

**P4 路线**　先确认服务器、授权、工作区与备份。对需要独占的文件验证实际签出，地图变更一起检查外部 Actor、依赖和删除项。版本回退后重开关卡。

更多依据见 [LFS 锁定](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-lock.adoc)、[GitHub LFS 计费](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) 和 [Git 属性](https://git-scm.com/docs/gitattributes)。

已有技能可选 `pr`、`code-review`。

## 4. 资产命名、依赖与性能预算

| 来源与选项 | 形式 | 选用条件与最小验证 |
|---|---|---|
| [UE Asset Naming Conventions](https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects) | 参考规范 | 按类型前缀、基础名、描述和变体建立项目表。分别给出自研、第三方和生成资产的适用范围与例外。 |
| [UE Data Validation](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine) | 编辑器插件 | 将命名、依赖和预算写成项目验证器。分别用合规和违规资产验证编辑器与命令行规则覆盖一致。 |
| [UE Asset Manager](https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-management-in-unreal-engine) | 引擎内置 | 按主资产及分块检查引用和烘焙后体积。核对指定地图载入的资源集合与目标平台包。 |
| [UE Reference Viewer](https://dev.epicgames.com/documentation/unreal-engine/reference-viewer-in-unreal-engine) | 引擎内置 | 改名、迁移或删除前查入向和出向依赖。用已知跨关卡引用检验检索结果。 |
| [Unreal Insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine) | 引擎工具 | 以固定设备、画质、路线和采样窗口比较帧耗时与内存追踪。保留原始 trace 和基线版本。 |
| [com.unity.project-auditor](https://docs.unity3d.com/Packages/com.unity.project-auditor@1.0/manual/index.html) | 项目包 | 确认编辑器和包版本兼容后审计项目。用已知问题验证报告定位，再结合构建报告及设备实测复核。 |
| [AYON](https://help.ayon.app/en/articles/2228078-working-with-unreal-in-ayon) | 可选服务 | 跨工具发布量大时评估。验证源文件、发布实例、产品版本和引擎导入路径可追溯，先核对插件版本。 |

**预算按目标硬件和场景设定。** 每条规则需明确单位、范围、测量方式、目标值、容差和例外有效期。用代表性关卡建立基线，分别记录源文件、烘焙结果和实际运行数据。

| 阶段 | 建议检查 | 可复核证据 |
|---|---|---|
| Blender 源资产 | 项目单位、轴向、应用修改器后的各级细节三角面、材质槽、贴图边长、骨骼与碰撞 | 源版本、导出预设、网格统计、引擎重导入对照 |
| 引擎导入 | 类型前缀、路径、引用完整性、纹理压缩、关卡直接与间接依赖 | 违规样例、验证日志、引用图 |
| 烘焙与分包 | 地图及分块大小、共享资源重复、补丁变化量 | 相同平台与配置下的构建报告和包差异 |
| 运行 | 固定路线的 CPU 与 GPU 帧耗时、P95/P99、内存峰值、流送停顿 | 设备、分辨率、画质、预热、采样窗口和原始追踪 |

[UE 数据验证](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine)命令行默认只运行 C++ 规则。若项目使用蓝图或 Python 验证器，需要另证其在持续集成中执行。运行期可对照 [Memory Insights](https://dev.epicgames.com/documentation/unreal-engine/memory-insights-in-unreal-engine) 和 [Stat Commands](https://dev.epicgames.com/documentation/unreal-engine/stat-commands-in-unreal-engine)。

已有技能可选 `asset-optimization`、`lod-pipeline`、`export-pipeline`、`game-performance`、`unreal-export`、`unity-export`。

## 5. 持续集成与构建基础设施

| 来源与选项 | 形式 | 选用条件与最小验证 |
|---|---|---|
| [GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) | 平台功能 | 按代码评审、定期构建和候选包分层。验证失败阻断、构建产物留存及不可信改动与私有构建机隔离。 |
| [BuildGraph](https://dev.epicgames.com/documentation/unreal-engine/buildgraph-for-unreal-engine) | 引擎内置 | 多目标构建用 XML 表达依赖和产物。故意让上游节点失败，验证依赖节点不能发布旧包。 |
| [Horde Build Automation](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-tutorial-for-unreal-engine) | 可选服务 | 已有 P4、BuildGraph 和专用构建机时评估。核对排队、机器池、任务日志、制品及失败恢复。 |
| [Derived Data Cache / Zen](https://dev.epicgames.com/documentation/unreal-engine/using-derived-data-cache-in-unreal-engine) | 引擎内置 | 对比冷、热缓存与离线重建。共享缓存限可信网络，原始资产与交付包需独立保存。 |
| [Unreal Build Accelerator](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-unreal-build-accelerator-and-remote-compilation-tutorial-for-unreal-engine) | 引擎工具 | 编译成为瓶颈后再评估本地或远程加速。比较同一提交的构建耗时，核对远端不可用时的恢复路径。 |
| [Unity Build Automation](https://docs.unity.com/en-us/build-automation) | 可选服务 | Unity 团队按成本和托管要求选用。核实目标平台、版本、构建凭据、制品下载与失败记录。 |

| 触发点 | 检查范围 | 保留证据 |
|---|---|---|
| 合并请求 | 命名与依赖、轻量测试、改动影响、配置检查 | 具体修订、失败日志和责任人 |
| 可信主干或定期任务 | 完整构建、烘焙、成包启动、代表性关卡和性能回归 | 引擎与 SDK 版本、报告、构建标识、制品摘要及保留期 |
| 发布候选 | 目标设备、升级存档、联网恢复、回退演练 | 同一制品的验收结果和上一个可用版本 |

[GitHub 自托管构建机](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/add-runners)需要隔离不可信变更和凭据，另核对[制品留存](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts)。Epic 的 [Horde 构建教程](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-tutorial-for-unreal-engine)以配置好的 Perforce 流为前提。评估时还要计入构建机、网络、缓存容量和维护成本。

已有技能可选 `diagnosing-bugs`、`unity-build-size`。

## 6. 平台 SDK 与构建前提

| 来源与选项 | 形式 | 选用条件与最小验证 |
|---|---|---|
| [Turnkey VerifySdk](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-turnkey-commandline-for-unreal-engine) | 引擎内置 | 先按平台检查 SDK 状态并保存日志。验证模式和安装操作分开，保留项目锁定版本。 |
| [MSVC / Visual Studio C++](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine) | 平台工具链 | Win64 项目按引擎矩阵选编译器、工作负载和工具集，实际编译一个项目模块。 |
| [Windows SDK](https://learn.microsoft.com/en-us/windows/apps/windows-sdk/) | 平台 SDK | 记录实际选中的 SDK 版本。用相同工具链完成链接并在目标 Windows 机器启动。 |
| [Android SDK / NDK / JDK](https://developer.android.com/studio) | 平台工具链 | 按引擎要求锁定工具、API 和 ABI。验证设备发现、开发包安装、启动及日志回收。 |
| [Xcode / Apple SDKs](https://developer.apple.com/xcode/system-requirements) | 平台工具链 | 核对 macOS、Xcode、SDK 与部署目标。真机测试另查签名和设备许可，记录安装与启动结果。 |
| [UE Linux toolchain](https://dev.epicgames.com/documentation/unreal-engine/linux-development-requirements-for-unreal-engine) | 平台工具链 | 根据目标架构选原生或交叉编译工具链。核对运行库，在目标 Linux 环境执行启动测试。 |
| [Unity Hub platform modules](https://docs.unity.com/en-us/hub/install-editors) | 编辑器模块 | 按编辑器精确版本与目标平台选择模块，验证切换构建目标并生成可启动的 Player。 |
| [Console SDK access (Xbox example)](https://dev.epicgames.com/documentation/unreal-engine/xbox-development-in-unreal-engine) | 参考规范 | 仅收录公开准入入口。逐平台确认开发者授权、保密协议、引擎支持和开发机，受限资料保留在授权环境中。 |

软件开发工具包（SDK）按具体引擎版本和目标组合选取。记录宿主系统、目标架构、引擎及插件、编译器、SDK、构建配置、测试设备和最后成功的修订。桌面编辑器可读场景与目标平台能出包分开记录。签名材料仅存于项目授权环境。

引擎兼容性另查 [UE Android](https://dev.epicgames.com/documentation/en-us/unreal-engine/automated-android-sdk-ndk-and-jdk-setup-in-unreal-engine)、[Unity Android](https://docs.unity3d.com/6000.0/Documentation/Manual/android-install-dependencies.html) 和 [UE Apple 平台](https://dev.epicgames.com/documentation/en-us/unreal-engine/ios-ipados-and-tvos-development-requirements-for-unreal-engine)。

已有技能可选 `unreal-packaging`、`unity-build-pipeline`。

## 7. 长期上下文与跨版本检索

| 来源与选项 | 形式 | 选用条件与最小验证 |
|---|---|---|
| [clangd](https://clangd.llvm.org/installation) | 独立工具 | 大型 C++ 工程使用真实编译数据库构建符号索引。验证跨模块跳转、宏配置和切换分支后的结果。 |
| [UE Asset Registry](https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-registry-in-unreal-engine) | 引擎内置 | 记录包路径、类型、标签与依赖，覆盖未加载资产。执行移动、删除、重扫后检查旧引用和重定向器。 |
| [SQLite FTS5](https://www.sqlite.org/fts5.html) | 库扩展 | 文档增多后可建本地全文索引。验证中文词组、决策编号、删除与重建，先确认本机构建支持 FTS5。 |
| [Git history / git log](https://git-scm.com/docs/git-log) | 参考规范 | 按路径、提交和内容变化追溯决策与实现。选一次已知回退交叉核对原因、受影响资产和最后可用版本。 |

长期检索分四类，各自保留原始来源。优先复用项目已有记录和本地工具。

| 要回答的问题 | 索引来源 | 失效检查 |
|---|---|---|
| 哪段代码实现了功能 | ripgrep、[Universal Ctags](https://docs.ctags.io/en/stable/man/ctags-json-output.5.html)、[Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp) 或 clangd | 已知符号改名后，复查实现、调用点和当前分支 |
| 为什么这样设计 | 设计文档、任务、决策记录、Git 历史，可选全文索引 | 被替代的决定需指向生效版本 |
| 哪些地图会受影响 | 资产注册表、引用图、导出版本和原始资产 ID | 移动、删除和重命名后重新扫描 |
| 哪个版本最后通过 | 构建标识、修订、环境、测试报告和试玩记录 | 切换目标平台或引擎版本后重新核对 |

索引标识应包含仓库、修订、引擎版本、平台和索引格式版本。分支切换后核对实际工作区，无法证明增量结果有效时从原始记录重建。排除密钥、受限 SDK 内容和派生缓存。用一次冷启动交接验收，要求新会话能找回生效决定、受影响关卡、最后通过的包和下一项未完成验收。

已有技能可选 `handoff`、`game-docs`、`writing-for-agents`。

使用多个 Agent 时，按 [Pi 与 Codex 兼容性与验收](pi-codex.md)复查内置记忆、外部索引和子任务交接，验证迟到或重复的结果不会造成误判。
