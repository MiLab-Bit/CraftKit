# 桌面游戏开发工具安装与验收

按项目选择 Unreal Engine、Unity、Blender 中的一项或多项。只做建模可以单装 Blender，做游戏可选目标引擎，再按资产流程加 Blender。已有的无头构建、测试和批处理不依赖本配置。

| 要做的工作 | 安装或复用 | 客户端连接方式 |
|---|---|---|
| Unreal 关卡、蓝图、资产检查 | Unreal Editor、内置 Unreal MCP、所需工具集 | 本机 HTTP，按编辑器实际端口连接 |
| Unity 场景与项目操作 | Unity 6 或更高版本、Unity CLI、项目内 Unity Pipeline | 客户端通过标准输入输出（stdio）启动 `unity mcp` |
| Blender 建模和导出 | Blender、uv、第三方 MCP for Blender 及其配套插件 | 客户端通过 stdio 启动桥接进程，进程再连接 Blender 插件 |

## 给安装 Agent

读取 [工具目录](../catalog.json) 和 [桌面配置](../profiles/editor-mcp.json)。按所选编辑器的 `entries` 顺序检查并复用依赖。内置插件和子命令无需另找同名安装包。将 `server` 字段转换为客户端原生配置，替换 Unity 路径占位符并核实 Unreal 地址。此 JSON 供选型和生成配置使用，不能直接覆盖客户端设置。

- 检查系统、显卡驱动、可用空间、项目版本、许可、目标平台模块和现有 MCP 注册。按项目锁定编辑器版本，遇到不兼容时记录原因，保留现有项目版本。
- 用本机客户端连接同一台机器上的编辑器。远程服务器的回环地址指向服务器自身。不要公开端口，不要把本机路径、账号或密钥提交到仓库。
- 先备份项目包清单、插件设置和客户端配置。只对可信项目启用工具，逐项核对写文件、运行代码、联网或付费操作。以下 Codex 命令会写入用户配置，先用 `codex mcp list` 排除重名和重复注册。选用其他客户端时按同样的传输方式配置。

## Unreal Engine

1. 查看项目 `.uproject` 的 `EngineAssociation`，核对自定义构建。按 [Epic 安装指南](https://dev.epicgames.com/documentation/en-us/unreal-engine/install-unreal-engine) 复用或安装匹配版本。C++ 项目再检查编译器和平台 SDK。
2. 在 **Edit → Plugins** 启用 **Unreal MCP**（插件标识 `ModelContextProtocol`）和所需工具集，按提示重启。若确需全部工具集，可启用 **All Toolsets**。UE 5.8 将这项功能标为实验性，缺少插件的版本先记录为受阻。
3. 在 **Editor Preferences** 搜索 **Model Context Protocol**，查看端口、路径和自动启动设置。按需启动时关闭 **Auto Start Server**，在编辑器控制台执行 `ModelContextProtocol.StartServer`。多个编辑器使用不同端口。
4. 按实际地址注册。也可用编辑器的 **Generate Client Config** 生成配置后合并，二选一。

```sh
codex mcp add unreal --url http://127.0.0.1:8000/mcp
```

只发现三个工具时先检查 Tool Search。调用 `list_toolsets`，再用 `describe_toolset` 查找可读取当前关卡或资产的工具，通过 `call_tool` 调用。工具集为空时回查插件启用情况。

参考 [Epic 5.8](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.8) 和 [当前版本说明](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)。不同版本的菜单位置和自动启动默认值可能不同。

## Unity

1. 按 `ProjectSettings/ProjectVersion.txt` 通过 [Unity Hub](https://unity.com/download) 选择编辑器和目标平台模块。先运行 `unity --version` 确认命中 [Unity CLI](https://docs.unity.com/en-us/unity-cli/use-unity-cli)。Windows 可用 `Get-Command unity -All` 排查编辑器同名程序。缺少 CLI 时可用 `winget install --id Unity.CLI --exact`。
2. 打开目标项目，在项目根目录运行下列命令。已登录且会话有效时跳过第一行。安装 [Pipeline](https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package) 会修改项目依赖，也可能安装 Agent 技能。已有相应包时先检查状态，避免重复安装。

```sh
unity auth login
unity pipeline install
```

3. 等编辑器编译结束，运行 `unity pipeline editors`，核对目标路径、连接状态和 `Pipeline: Installed`。将下例路径替换为目标项目绝对路径，确保客户端能在自己的环境中找到 Unity CLI。

```sh
codex mcp add unity -- unity mcp --project-path "D:/Games/My Project"
```

也可用 `unity mcp configure --list` 查看客户端，再用 `unity mcp configure <client> --dry-run` 预览，确认后去掉预览参数。只选一种注册方式。Unity 已[弃用旧版 AI Assistant 内置 MCP 服务](https://docs.unity.com/en-us/unity-cli/replace-mcp-server-unity-cli)。已有第三方桥接的项目应先评估兼容性，保留可用配置，避免两个服务同时控制同一项目。

## Blender

1. 复用或安装 [Blender](https://www.blender.org/download/) 和 [uv](https://github.com/astral-sh/uv)。以下示例选用 [MCP for Blender 2.6.6](https://pypi.org/project/mcp-for-blender/2.6.6/)，需 Python 3.10 或更高版本。若已有其他版本，先核对插件和服务端是否匹配。
2. 先看插件目标目录，多个版本并存时用 `BLENDERMCP_ADDONS_DIR` 指定选中版本的插件目录。确认后安装。

```sh
uvx mcp-for-blender@2.6.6 addon-paths
uvx mcp-for-blender@2.6.6 install-addon
```

3. 在 **Edit → Preferences → Add-ons** 启用 **MCP for Blender**。建议关闭插件的 **Auto-Start Server**，按需在 3D 视图按 **N** 打开插件面板，检查或启动服务。保持本机监听。默认端口 `9876` 供桥接进程与插件通信，不要把它填入 MCP 客户端的 HTTP 地址。后台模式 `blender -b` 可用于批量导出，实时桥接需要图形会话。
4. 由一个客户端启动桥接进程。示例关闭遥测与更新检查，并启用上游脚本校验。该校验仍需配合代码审查。保留付费生成和云渲染功能的关闭状态。

```sh
codex mcp add blender --env DISABLE_TELEMETRY=true --env BLENDERMCP_NO_UPDATE_CHECK=1 --env BLENDER_MCP_SAFE_MODE=1 -- uvx mcp-for-blender@2.6.6
```

## 技能和跨工具验收

从 [技能清单](../skills/manifest.json) 按 `repo_subpath` 选择 `skill_directory` 下所需技能。跨工具制作资产时按目标引擎从 `blender-skills` 加选 [unity-export](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/unity-export/SKILL.md) 或 [unreal-export](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/unreal-export/SKILL.md)。两项都可以安装，沿用同一份上游检出。

| 检查 | 通过条件 |
|---|---|
| 安装 | 记录真实版本和路径，编辑器正常打开测试项目，插件正常加载 |
| 注册与发现 | 重新打开客户端，核对目标服务，完成 MCP 初始化和工具列表查询 |
| 真实读取 | 在临时场景中手动放置一个名称唯一的对象。让 Agent 通过 MCP 列出对象，核对名称和所在场景。Blender 可用 `get_scene_info`，引擎按已发现的工具选择只读操作 |
| 跨工具导入 | 选用 Blender 和引擎时，导出带方向标记、边长 1 米的 FBX 测试立方体。导入目标引擎并保存重开，核实朝向、材质槽和尺寸。默认约定下 Unity 边长 1 单位、Unreal 边长 100 厘米，示例容差 1% |

若服务与 Codex 协商启用 MCP Tasks，按 [Pi 与 Codex 兼容性与验收](pi-codex.md)检查进度、取消和最终产物。收到任务 ID 后仍须等待最终结果。

在本机 `STACK.md` 分项记录版本、调用、实际结果和 PASS / FAIL / BLOCKED，未选择的组合记为跳过。结束后关闭临时服务。回退时仅移除本次新增的客户端条目，恢复对应插件设置、包清单和锁文件，保留已有工具及其他项目变更。
