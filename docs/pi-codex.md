# Pi 与 Codex 兼容性与验收

**2026-12-24 整理 · 发布日期按上游 UTC 记录。** 先核对运行机器上的实际版本，再验证会话隔离和长任务收尾。使用 Pi 自定义模型的项目还要检查降级配置。以下检查均待在目标环境执行。

[CraftKit v1.5 目录](../catalog.json)记录过 Codex 0.178.0、Context Mode 2.2.20 和 Codebase Memory MCP 0.13.0。这些是历史观测值。Pi 是候选调度端。本文不调整安装清单，客户端适配归 [Craftbase](https://github.com/MiLab-Bit/Craftbase)。

## 正式发布

### 2026-12-21 · [Pi Coding Agent 1.11.0](https://github.com/earendil-works/pi/releases/tag/v1.11.0)

| 官方行为 | 对 CraftKit 的影响与建议 |
| --- | --- |
| [模型配置](https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/docs/models.md)允许在 `models.json` 中以 `type` 和匹配的 `api` 声明 `classifier`、`image`。旧版会忽略类型，按聊天模型载入。配置覆盖项的同名请求头现在优先于扩展定义。 | 为新旧 Pi 分开保存配置。回退前还原旧文件，并检查代理认证头的来源，日志中只记字段名。可用 [`ctx.modelRegistry.classify()`](https://docs.earendil.com/pi/latest/models#use-decision-models) 做任务分类，授权仍由调度端单独判断。 |
| [运行时生命周期](https://github.com/earendil-works/pi/issues/11692)修复切换会话后退出可能丢失 OAuth 登录的问题。会话替换时会释放被淘汰的模型运行时，停止刷新并等待凭据写入结束。 | 检查 `/new`、`/resume`、`/fork` 和 RPC 的 `new_session`。工厂可持续共享同一个有效实例，不能再返回已经 `dispose()` 的实例。 |
| [工具调用诊断](https://github.com/earendil-works/pi/releases/tag/v1.11.0)新增 `ToolDefinition.directCallError`。启用 `codemode` 时，直接调用仅脚本可用的工具会提示改用 `await tools.X(args)`，此前只报找不到工具。 | Pi 已[原生支持 MCP](https://docs.earendil.com/pi/latest/mcp) 的标准输入输出（stdio）和流式 HTTP。先检查工具暴露方式，再排查连接。不要因这条错误重复注册服务或放宽权限。 |

### 2026-12-23 · [Codex CLI 0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)

| 官方行为 | 对 CraftKit 的影响与建议 |
| --- | --- |
| [长任务](https://github.com/openai/codex/pull/68372)协商成功后，MCP 服务可以先返回任务 ID。Codex 释放调用槽，以 `tasks/get` 查询并用 `tasks/update` 补充输入。短暂轮询失败不会重发原调用。中断时会请求取消。 | 对索引、导出或构建，先查服务能力。传输方式不能证明支持 Tasks。中断后核对服务端状态和产物，避免重复提交有副作用的操作。 |
| [进度事件](https://github.com/openai/codex/pull/68972)进入终端界面和 `codex exec --json` 的 `item.updated` 事件，字段为 `item.progress`。App Server 发送 `item/mcpToolCall/progress`。 | 无头端按调用 ID 更新同一条记录。App Server 同时匹配线程、轮次和条目 ID。完成或中断时清掉进度。只有最终结果成功且产物验收通过才能记为 PASS。 |
| [本地新任务与审查](https://github.com/openai/codex/pull/68947)可用 `--no-read-memories` 关闭本次内置记忆读取，生成策略保持原状，托管策略可拒绝覆盖。[自动压缩](https://github.com/openai/codex/pull/68618)在轮次开始前计入新输入文本的估算量，但不把新输入放进旧历史摘要。 | 单独核对项目指令、第三方 Context Mode 钩子和 Codebase Memory MCP 的检索结果。长日志保留原件，只传摘要、路径和修订号。比较相同输入下的令牌用量，避免两层摘要漏掉错误。 |
| [默认审批](https://github.com/openai/codex/pull/68884)在未指定审核方、端点符合要求、Guardian 可用且策略允许的 `workspace-write` 会话中改由自动审核。显式设置和托管要求仍有效。 | 需要人工审核时，本地 `exec` 新建、恢复和分叉可用 [`--approvals-reviewer user`](https://github.com/openai/codex/pull/68935)。该参数不适用于 `exec review`、云端或远程会话。无头任务遇到待审批操作应暂停并记录，不能据此推定已获授权。 |
| 托管协作修复了[主 Agent 最终答复期间暂缓的回信可能丢失唤醒](https://github.com/openai/codex/pull/68501)及[关闭时迟到消息触发新工作](https://github.com/openai/codex/pull/68887)的问题。 | 自建 Pi/dsh 调度仍需记录未完成的子任务、处理迟到回信，并按任务 ID 去重。不能假定跨客户端会继承相同的唤醒机制、上下文或权限。 |

## 预发布观察

以下日期对应 Codex 仓库预发布标签。SDK 包的发版时间和可用接口要分别核对，不能从 CLI 版本推定。

- **12 月 23 日 · [0.181.0-alpha.3](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.3)**。[技能发现](https://github.com/openai/codex/pull/70175)为每次目录遍历和相关文件读取设置 60 秒超时，超时后报告并跳过受影响的目录或技能。启动成功仍可能缺少验收技能。核对项目选中的技能名称与实际加载路径，缺少必需项就记录阻塞。
- **12 月 23 日 · [0.181.0-alpha.12](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.12)**。[TypeScript SDK](https://github.com/openai/codex/pull/70271)从调用 `codex exec` 改为每轮启动 `codex app-server --listen stdio://`，用线程 ID 恢复。[实验性函数工具](https://github.com/openai/codex/pull/70272)需每轮传入回调。包装器若只识别旧命令，应先保留已验证的 SDK 与 CLI 组合。迁移测试要跨两轮恢复同一线程并调用只读函数，确认只执行本轮回调。
- **同一预发布周期**。[Python SDK](https://github.com/openai/codex/pull/70259)提供 Pydantic `output_type` 与结果字段 `parsed`，不能同时传 `output_schema`。解析失败捕获 `OutputParseError`。格式正确后仍要验证报告中的修订、测试退出码和产物路径。

## 最小验收

在临时项目或隔离副本中执行。先记录 `pi --version`、`codex --version`、实际 SDK 版本、启用的钩子、MCP 服务与有效权限。只测试已选组件，先用 `codex exec --help` 确认参数可用。

| 检查 | 最小复现 | 通过标准 |
| --- | --- | --- |
| 记忆与检索隔离 | 用无敏感信息的测试仓库，在内置记忆和源码中各放一个不同标记。新开两次本地任务，分别指定 `--read-memories` 和 `--no-read-memories`。两次均关闭测试配置中的 Context Mode，让 Codebase Memory MCP 经 stdio 查同一符号，检查输入记录和工具轨迹。 | 对照组读到内置标记，关闭组未注入它。两次检索都指向当前修订的正确文件。再单独启用 Context Mode 比较摘要与原文，关键错误和文件位置一致。无法观察输入或策略禁止切换时记 BLOCKED。 |
| MCP 长任务 | 选已协商 Tasks 的测试服务，用 `codex exec --json` 发起一次延时只读查询。让一次轮询短暂失败，第二轮另测中断。 | 每轮原始调用只有一次。进度归属正确，正常轮收到最终结果，中断轮无成功记录且核对了服务端状态。只支持同步调用时，单独验收同步路径。 |
| Pi 会话切换 | 用模拟凭据存储延迟一次刷新，在刷新期间发送 `new_session`，正常退出并重启。 | 旧实例不再发起刷新，已开始的写入完成，重启可读到新凭据。不要使用生产令牌。 |
| 桌面编辑器 | 按[编辑器 MCP 清单](editor-mcp.md)先读唯一命名对象，再用 Blender 导出带方向标记的 1 米立方体，导入选定引擎并保存重开。 | Unity 默认边长 1 单位或 Unreal 默认 100 厘米，误差不超过 1%，朝向、材质槽正确。Unity 的 stdio、Unreal 的 HTTP 和 Blender 第三方桥接分别记录。 |

## 候选协作流程

以下分工处于探索阶段。可用一次[跨会话冷启动验收](game-production.md)验证交接和权限边界。

1. Pi 给任务分配唯一 ID，固定仓库修订、允许路径、工具和截止条件。Claude 输出计划与可复核的通过标准。
2. Pi/dsh 在隔离工作区执行，交接实际修订、变更清单、命令、退出码、原始日志和产物位置。并发子任务分别记录工作区和写入范围。
3. Codex 用新会话独立复核。故意让一个子任务迟到，再重复发送同一条结果。缺少必需结果时不得通过，重复回信只计一次，关闭后不得重新启动执行。子任务不能获得未授予的编辑器写权限。

在本机 `STACK.md` 按项记录 PASS、FAIL、BLOCKED，未选组件记为跳过。失败时保留脱敏证据，恢复测试前的客户端、配置和锁文件。重试前先确认旧任务是否仍在运行。

## 后续核对

从 [Pi 更新日志](https://pi.dev/changelog)、[版本发布](https://github.com/earendil-works/pi/releases)和[技术文档](https://docs.earendil.com/pi/latest)交叉核对。Codex [旧更新日志](https://developers.openai.com/codex/changelog/)已转至 [ChatGPT Learn](https://learn.chatgpt.com/docs/changelog)，与[版本发布](https://github.com/openai/codex/releases)合并核对。按项目、能力、版本和实际行为去重，仅在适用范围、风险或处理方式改变时修订。来源不可用时保留上次成功核对位置，待补查。
