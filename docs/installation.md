# Installation guide

1. Inspect OS, architecture, disk, existing executables and Agent capabilities. Select engineering, context, game or art entries according to the task; agent and reference entries are optional.
2. Resolve official upstream, license, supported platform, package identity, release asset and checksum. Observed versions are not guaranteed available; null means unpinned. Do not guess URLs or execute arbitrary upstream scripts.
3. Present an installation plan before changing system packages, global config or services. Prefer existing tools, user-local binaries, isolated environments and project-local npm dependencies.
4. Install approved entries only. For skills inspect SKILL.md and dependencies, resolve name collisions, select the documented subset; do not blindly register all skills. Native client configuration differs. Do not enable RTK hooks alongside Context Mode without checking overlap.
5. Verify versions, smoke tests, symlinks, MCP registration and actual Agent invocation separately. Editor bridges and code index stay inactive until needed. Model credentials remain local; do not change existing services.
6. Record installed versions, commits, checksums, exact skill paths, PASS/FAIL, deferred items and disk usage in a local STACK.md. Roll back only changes made in this session.

This catalog is a download planning input, not an executable installer. No claim of cross-client end-to-end validation.

## Desktop editors

Use the [desktop setup guide](editor-mcp.md) and [machine-readable profile](../profiles/editor-mcp.json) for Unreal Engine, Unity and Blender. Select any combination. Reuse existing editors, install missing dependencies in order, then verify the actual project through MCP. Headless builds and batch exports can run without live editor bridges.

## Pinned skill selection

Use [manifest.json](../skills/manifest.json) as the authoritative skill selection list; CSV and Markdown are derived views. Group by upstream URL and commit, fetch each repository once, check out the recorded commit, inspect the listed directory and SKILL.md, then register only approved skills using the client's native mechanism. `.` denotes repository root. Resolve SDK_ROOT locally for Ren'Py; install its SDK separately. Do not assume Unity, Unreal, Roblox, browser or Claude-specific skills are executable on a headless Codex host. Check dependencies and client compatibility before activation. The 230 selectable skills include two desktop export additions beyond the original 228 registrations.
