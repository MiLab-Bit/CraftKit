# Selection policy

- Native first, open-source first, CLI first, thin core and deep expertise.
- Recommended: useful general capabilities, subject to platform and dependency review. Optional: domain or client-specific. Standby: installed in the historical baseline but not necessarily activated. Reference: read or extract only.
- Prefer one tool per overlapping purpose; use project dependencies rather than global installation for heavy frameworks and services.
- Exclude independent model evaluation/rubric harnesses, paid integrations without approval, mandatory editor dependencies on headless hosts, and redundant plugin runtime wrappers.
- Desktop projects may install Unreal Engine, Unity, Blender, their MCP integrations and matching export skills. Prefer the engine’s supported integration for the selected version. Keep these optional on headless hosts.
- Keep deferred tools in the catalog as candidates, not installed claims. Recheck upstream identity and license before promotion.
- Record source URLs, observed versions, exact commits and integrity evidence when available; never invent missing pins.
- Never publish host addresses, credentials, usernames or private configuration.
- Review changes using Git. No automatic updates or downloads.
- `observed_version` records what the host or the GUI installer actually provides. Entries installed through `apt` or bundled with an engine track that channel, so `scripts/craftkit.py pins` reports DRIFT against newer upstream releases on purpose; the entry notes must say why. Only npm, PyPI and vendor release tags are written back automatically, and only after review.

The JSON skill manifest is authoritative for exact selected skill names, source commits and repository-relative directories. CSV and Markdown are derived views. Preserve SDK and skill as distinct catalog entries. Update all three views together; validate counts, uniqueness and source pins. Do not treat registration as proof of execution compatibility.
