# Installation guide

1. Inspect OS, architecture, disk, existing executables and Agent capabilities. Select engineering, context, game or art entries according to the task; agent and reference entries are optional.
2. Resolve official upstream, license, supported platform, package identity, release asset and checksum. Observed versions are not guaranteed available; null means unpinned. Do not guess URLs or execute arbitrary upstream scripts.
3. Present an installation plan before changing system packages, global config or services. Prefer existing tools, user-local binaries, isolated environments and project-local npm dependencies.
4. Install approved entries only. For skills inspect SKILL.md and dependencies, resolve name collisions, select the documented subset; do not blindly register all skills. Native client configuration differs. Do not enable RTK hooks alongside Context Mode without checking overlap.
5. Verify versions, smoke tests, symlinks, MCP registration and actual Agent invocation separately. Blender bridge and code index stay inactive until needed. Model credentials remain local; do not change existing services.
6. Record installed versions, commits, checksums, exact skill paths, PASS/FAIL, deferred items and disk usage in a local STACK.md. Roll back only changes made in this session.

This catalog is a download planning input, not an executable installer. No claim of cross-client end-to-end validation.
