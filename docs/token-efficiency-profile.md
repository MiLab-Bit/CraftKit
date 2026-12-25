# Token Efficiency / Token 效率

Research candidates, not installed or verified. Applies to Pi and DSH product engineering and Codex game production where compatible. Provider-neutral. Prefer free local tools; verify licenses and runtime compatibility.

## Candidate tools

| Tool | Role | Priority |
|---|---|---|
| [mcpc](https://github.com/apify/mcpc) | MCP CLI, persistent sessions, OAuth, progressive discovery | P0 |
| [mcp-compressor](https://github.com/atlassian-labs/mcp-compressor) | Lazy schema expansion | P0 |
| [lazy-tool](https://github.com/mcp-shark/lazy-tool) | Local Go/SQLite tool discovery | P0 |
| [mcp-compress-router](https://github.com/ameshkov/mcp-compress-router) | Shared MCP router | P1 |
| [mcp2cli](https://github.com/mcp2cli/source-code) | CLI bridge | P1 |
| [pi-condense](https://github.com/jjuraszek/pi-condense) | Recoverable historical output pruning | P0 |
| [pi-token-goat](https://github.com/eSaadster/pi-token-goat) | Pi hooks for reads, output and skills | P0 experimental |
| [pi-logzip](https://github.com/mmkumar5401/pi-logzip) | Repetitive log encoding | P1 |
| [token-optimizer](https://github.com/alexgreensh/token-optimizer) | Output filters and measurement reference | P1 |
| [Pi native compaction](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/rpc-commands.md) | Baseline compaction and usage reporting | baseline |

Research date 2026-12-25. Upstream README claims are not independent measurements. lazy-tool reports 1701 to 915 input tokens per turn on its own benchmark; do not generalize.

## Design

Reuse Context Mode, RTK, Codebase Memory MCP, jq, ripgrep, ast-grep and existing browser/CLI candidates. Select one MCP discovery route and one output filtering layer per command. Do not stack overlapping hooks without measured benefit. Prefer official cloud CLI with field projection and pagination; keep raw results locally with access control and bounded retrieval. Skills use short manifests and on-demand instructions; never remove mandatory safety or acceptance requirements. Keep stable prompt prefixes where supported. Preserve exit codes, distinct errors, warnings, evidence and raw output references. Never expose credentials in summaries or logs. No autonomous production writes.

## Benchmark

Compare native runtime baseline, existing CraftKit, then one candidate at a time, on identical model/version/settings and tasks. Tasks: cloud read-only inventory, incident log diagnosis, repository change with tests, browser competitor research, long session recovery. Repeat at least five times; separate cold/warm cache. Measure provider-reported input/output/cache usage, total calls, wall time, task success, evidence completeness and recovery fidelity. Include compression calls and discovery overhead. Proposed promotion gate: >=20% median total input reduction on target workload, no acceptance regression or lost critical evidence; report cache and latency separately. DSH compatibility pending. No claims of savings until tested.
