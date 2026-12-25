#!/usr/bin/env python3
"""CraftKit repository maintenance and validation.

Standard library only, no network required for `build` and `check`.

    python3 scripts/craftkit.py build     # regenerate README inventory + skills/inventory.md
    python3 scripts/craftkit.py check     # offline consistency checks (CI gate)
    python3 scripts/craftkit.py links     # network link health (weekly CI job)

Sources of truth:
    catalog.json          tool entries
    skills/manifest.json  pinned skills
Everything rendered from them (README table, skills/inventory.md) is derived and
must not be edited by hand.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

_ROOT_OVERRIDE = os.environ.get("CRAFTKIT_ROOT")
ROOT = Path(_ROOT_OVERRIDE).resolve() if _ROOT_OVERRIDE else Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CATALOG = ROOT / "catalog.json"
MANIFEST = ROOT / "skills" / "manifest.json"
INVENTORY = ROOT / "skills" / "inventory.md"
ALLOWLIST = ROOT / "scripts" / "link-allowlist.json"
PIN_SOURCES = ROOT / "scripts" / "pin-sources.json"

BEGIN = "<!-- catalog-table:begin -->"
END = "<!-- catalog-table:end -->"
INVENTORY_BEGIN = "<!-- skill-inventory:begin -->"
INVENTORY_END = "<!-- skill-inventory:end -->"

CATEGORY_ORDER = ["agent", "context", "engineering", "skills", "game", "art", "reference"]
STATUS_ALLOWED = {"recommended", "optional", "standby", "reference"}

TABLE_HEAD = [
    "| Tool | 中文 | Observed version / 记录版本 | Selection / 选型 |",
    "|---|---|---|---|",
]


def load_json(path: Path):
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def catalog():
    return load_json(CATALOG)


def manifest():
    return load_json(MANIFEST)


# --------------------------------------------------------------------------- build


def render_catalog_table() -> str:
    data = catalog()
    lines = [
        BEGIN,
        "<!-- 由 scripts/craftkit.py build 从 catalog.json 生成，请勿手改 / "
        "generated from catalog.json by scripts/craftkit.py build, do not edit by hand -->",
        "",
    ]
    for category in CATEGORY_ORDER:
        entries = [e for e in data["entries"] if e.get("category") == category]
        if not entries:
            continue
        lines.append(f"### {category}")
        lines.append("")
        lines.extend(TABLE_HEAD)
        for entry in entries:
            upstream = (entry.get("upstream") or "").strip()
            internal = entry.get("visibility") == "internal"
            if upstream:
                name = f"[{entry['id']}]({upstream})"
            elif internal:
                name = f"{entry['id']} (`internal`)"
            else:
                name = entry["id"]
            version = entry.get("observed_version") or "Unpinned"
            zh = entry.get("zh") or ""
            lines.append(f"| {name} | {zh} | {version} | {entry['status']} |")
        lines.append("")
    lines.append(END)
    return "\n".join(lines)


def repo_label(url: str) -> str:
    match = re.match(r"https?://github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$", url or "")
    if match:
        return f"{match.group(1)}/{match.group(2)}"
    return url or "(unspecified source)"


def render_skill_inventory() -> str:
    data = manifest()
    skills = data["skills"]
    groups: dict[tuple[str, str], list[dict]] = {}
    for skill in skills:
        key = (skill["upstream_url"], skill.get("commit", ""))
        groups.setdefault(key, []).append(skill)

    ordered = sorted(groups.items(), key=lambda kv: (-len(kv[1]), repo_label(kv[0][0])))
    repos = len(ordered)

    lines = [
        INVENTORY_BEGIN,
        "<!-- 由 scripts/craftkit.py build 从 skills/manifest.json 生成，请勿手改 / "
        "generated from skills/manifest.json by scripts/craftkit.py build, do not edit by hand -->",
        "",
        f"{data['total']} selectable skills across {repos} pinned repositories.",
        "Selection does not imply registration or runtime compatibility.",
        "",
    ]
    for (url, commit), items in ordered:
        label = repo_label(url)
        lines.append(f"## {label} ({len(items)})")
        lines.append("")
        if url and "MiLab-Bit/" not in url:
            lines.append(f"[Upstream]({url}/tree/{commit}) · `{commit}`")
        else:
            lines.append(f"Internal repository, not public · `{commit}`")
        lines.append("")
        lines.extend(["| Skill | Repository directory |", "|---|---|"])
        for skill in sorted(items, key=lambda s: s["name"]):
            lines.append(f"| {skill['name']} | `{skill['repo_subpath']}` |")
        lines.append("")
    lines.append(INVENTORY_END)
    return "\n".join(lines)


def replace_block(text: str, begin: str, end: str, body: str, path: Path) -> str:
    if begin not in text or end not in text:
        raise SystemExit(f"{path}: missing markers {begin} / {end}")
    head, rest = text.split(begin, 1)
    _, tail = rest.split(end, 1)
    return head + body + tail


def cmd_build(check_only: bool) -> int:
    readme = README.read_text(encoding="utf-8")
    new_readme = replace_block(readme, BEGIN, END, render_catalog_table(), README)

    inventory = INVENTORY.read_text(encoding="utf-8")
    new_inventory = replace_block(
        inventory, INVENTORY_BEGIN, INVENTORY_END, render_skill_inventory(), INVENTORY
    )

    stale = []
    if new_readme != readme:
        stale.append(README)
    if new_inventory != inventory:
        stale.append(INVENTORY)

    if check_only:
        for path in stale:
            print(f"STALE {path.relative_to(ROOT)}: run `python3 scripts/craftkit.py build`")
        return 1 if stale else 0

    for path, content in ((README, new_readme), (INVENTORY, new_inventory)):
        if content != path.read_text(encoding="utf-8"):
            path.write_text(content, encoding="utf-8")
            print(f"updated {path.relative_to(ROOT)}")
    return 0


# --------------------------------------------------------------------------- check


def slugify(heading: str) -> str:
    """Reproduce GitHub's heading anchor rule.

    Lowercase, drop punctuation (the dot in v1.5, slashes, dashes), then turn each
    remaining space into one hyphen without collapsing runs -- GitHub keeps
    consecutive hyphens, so `Tool Inventory / 具体清单` becomes `tool-inventory--具体清单`.
    """
    text = heading.strip().lower()
    text = re.sub(r"[`*_]", "", text)
    text = re.sub(r"[^\w\u4e00-\u9fff\- ]", "", text)
    return text.strip().replace(" ", "-")


def headings(text: str) -> list[tuple[int, str]]:
    return [
        (len(m.group(1)), m.group(2).strip())
        for m in re.finditer(r"^(#{1,6})\s+(.*)$", text, re.M)
    ]


def md_files() -> list[Path]:
    files = [README, INVENTORY]
    files += sorted((ROOT / "docs").glob("*.md"))
    return files


def check_catalog(errors: list[str], warnings: list[str]) -> None:
    data = catalog()
    for key in ("schema_version", "entries"):
        if key not in data:
            errors.append(f"catalog.json: missing '{key}'")
    entries = data.get("entries", [])
    seen: dict[str, dict] = {}
    for entry in entries:
        eid = entry.get("id")
        if not eid:
            errors.append("catalog.json: entry without id")
            continue
        if eid in seen:
            errors.append(f"catalog.json: duplicate id '{eid}'")
        seen[eid] = entry
        if entry.get("category") not in CATEGORY_ORDER:
            errors.append(f"catalog.json: {eid} has unknown category '{entry.get('category')}'")
        if entry.get("status") not in STATUS_ALLOWED:
            errors.append(f"catalog.json: {eid} has unknown status '{entry.get('status')}'")
        upstream = (entry.get("upstream") or "").strip()
        if upstream and not re.match(r"^https?://", upstream):
            errors.append(f"catalog.json: {eid} upstream is not an http(s) URL")
        if not upstream and entry.get("visibility") != "internal":
            errors.append(
                f"catalog.json: {eid} has no upstream; mark it \"visibility\": \"internal\" or add one"
            )
        if not entry.get("zh"):
            warnings.append(f"catalog.json: {eid} has no zh name; the inventory row is hard to read for Chinese readers")
        version = entry.get("observed_version")
        if version is not None and not isinstance(version, str):
            errors.append(f"catalog.json: {eid} observed_version must be a string or null")
    if data.get("catalog_version") and not re.match(r"^\d+\.\d+$", str(data["catalog_version"])):
        warnings.append("catalog.json: catalog_version should look like 1.5")


def check_manifest(errors: list[str]) -> None:
    data = manifest()
    skills = data.get("skills", [])
    if data.get("total") != len(skills):
        errors.append(f"manifest.json: total {data.get('total')} != {len(skills)} skills")
    names: set[str] = set()
    for skill in skills:
        name = skill.get("name")
        if not name:
            errors.append("manifest.json: skill without name")
            continue
        if name in names:
            errors.append(f"manifest.json: duplicate skill '{name}'")
        names.add(name)
        url = skill.get("upstream_url") or ""
        if not re.match(r"^https?://", url):
            errors.append(f"manifest.json: {name} upstream_url is not an http(s) URL")
        if not re.match(r"^[0-9a-f]{40}$", skill.get("commit") or ""):
            errors.append(f"manifest.json: {name} commit is not a 40-character sha")
        if not skill.get("repo_subpath"):
            errors.append(f"manifest.json: {name} has no repo_subpath")


def check_links_internal(errors: list[str]) -> None:
    for path in md_files():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        slugs = [slugify(h) for _, h in headings(text)]
        counts: dict[str, int] = {}
        for slug in slugs:
            counts[slug] = counts.get(slug, 0) + 1
        for match in re.finditer(r"\[([^\]]*)\]\(([^)\s]+)\)", text):
            target = match.group(2)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                anchor = target[1:]
                if anchor not in counts:
                    errors.append(f"{rel}: dead anchor '{target}'")
                continue
            file_part = target.split("#", 1)[0]
            if not file_part:
                continue
            resolved = (path.parent / file_part).resolve()
            if not resolved.exists():
                errors.append(f"{rel}: missing file target '{target}'")


def section_body(text: str, title: str) -> str | None:
    pattern = re.compile(rf"^## {re.escape(title)}\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return None
    rest = text[match.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def check_bilingual(errors: list[str]) -> None:
    text = README.read_text(encoding="utf-8")
    english, chinese = section_body(text, "English"), section_body(text, "简体中文")
    if english is None or chinese is None:
        errors.append("README: missing '## English' or '## 简体中文' section")
        return

    def structure(body: str):
        subs = [(len(m.group(1)), m.group(2).strip()) for m in
                re.finditer(r"^(###)\s+(.*)$", body, re.M)]
        numbers = [s.split(".")[0] for _, s in subs]
        rows = [len(re.findall(r"^\| .*\|$", part, re.M))
                for part in re.split(r"^### .*$", body, flags=re.M)[1:]]
        return numbers, rows

    en_numbers, en_rows = structure(english)
    zh_numbers, zh_rows = structure(chinese)
    if en_numbers != zh_numbers:
        errors.append(
            f"README: section numbering differs EN={en_numbers} ZH={zh_numbers}"
        )
    if len(en_rows) != len(zh_rows):
        errors.append(f"README: {len(en_rows)} EN tables vs {len(zh_rows)} ZH tables")
    for idx, (a, b) in enumerate(zip(en_rows, zh_rows), start=1):
        if a != b:
            errors.append(f"README: table #{idx} row count differs EN={a} ZH={b}")


def check_derived(errors: list[str]) -> None:
    if cmd_build(check_only=True) != 0:
        errors.append("README/skills-inventory: generated block is stale")


# --------------------------------------------------------------------------- links


def load_allowlist() -> list[dict]:
    if not ALLOWLIST.exists():
        return []
    return load_json(ALLOWLIST).get("allow", [])


def url_targets() -> list[str]:
    pattern = re.compile(r"https?://[^\s)\"'<>`]+")
    seen: dict[str, None] = {}
    for path in md_files():
        for url in pattern.findall(path.read_text(encoding="utf-8")):
            seen.setdefault(url.rstrip(".,"), None)
    for data in (catalog(), manifest()):
        for item in data.get("entries", data.get("skills", [])):
            url = (item.get("upstream") or item.get("upstream_url") or "").strip()
            if url.startswith("http"):
                seen.setdefault(url, None)
    return sorted(seen)


def probe(url: str) -> tuple[str, int | str]:
    headers = {"User-Agent": "CraftKit-LinkCheck/1.0 (+https://github.com/MiLab-Bit/CraftKit)"}
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                if response.status < 400:
                    return url, response.status
                last = response.status
        except urllib.error.HTTPError as exc:
            last = exc.code
            if method == "HEAD" and exc.code in (403, 405, 429):
                continue
        except Exception as exc:  # noqa: BLE001 - network noise is expected
            last = type(exc).__name__
            if method == "HEAD":
                continue
    return url, last if isinstance(last, int) else 0


def probe_json(url: str, token: str | None = None):
    headers = {
        "User-Agent": "CraftKit-PinCheck/1.0 (+https://github.com/MiLab-Bit/CraftKit)",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.load(response)
    except Exception:  # noqa: BLE001 - any failure means "cannot resolve"
        return None


def latest_npm(package: str) -> tuple[str, str] | None:
    version = (probe_json("https://registry.npmjs.org/" + package.replace("/", "%2f") + "/latest") or {}).get("version")
    return (version, "npm") if version else None


def latest_pypi(package: str) -> tuple[str, str] | None:
    version = ((probe_json(f"https://pypi.org/pypi/{package}/json") or {}).get("info") or {}).get("version")
    return (version, "pypi") if version else None


def latest_github_release(repo: str, token: str | None, pattern: str | None = None):
    release = probe_json(f"https://api.github.com/repos/{repo}/releases/latest", token) or {}
    tag = release.get("tag_name")
    if not tag:
        return None
    if pattern:
        match = re.search(pattern, tag)
        return (match.group(1), "github-release") if match else None
    return tag, "github-release"


def latest_github_tags(repo: str, token: str | None, pattern: str | None = None):
    tags = probe_json(f"https://api.github.com/repos/{repo}/tags?per_page=100", token)
    if not isinstance(tags, list):
        return None
    best: tuple[tuple[int, ...], str] | None = None
    for tag in tags:
        name = tag.get("name", "")
        match = re.search(pattern, name) if pattern else None
        if not match:
            continue
        value = match.group(1)
        try:
            key = tuple(int(part) for part in value.split("."))
        except ValueError:
            continue
        if best is None or key > best[0]:
            best = (key, value)
    return (best[1], "github-tags") if best else None


def latest_unity_package(package: str):
    data = probe_json(f"https://packages.unity.com/{package}") or {}
    version = (data.get("dist-tags") or {}).get("latest")
    return (version, "unity-package") if version else None


def latest_github(upstream: str, token: str | None):
    """Return (version, source). release = published release tag, tag = newest tag.

    A fallback tag list is reported but never auto-written: tag ordering is not a
    version ordering (FFmpeg, Krita and skills repositories all sort differently).
    """
    match = re.match(r"https?://github\.com/([^/]+)/([^/#?]+)", upstream or "")
    if not match:
        return None
    repo = f"{match.group(1)}/{match.group(2)}"
    release = probe_json(f"https://api.github.com/repos/{repo}/releases/latest", token) or {}
    if release.get("tag_name"):
        return release["tag_name"], "release"
    tags = probe_json(f"https://api.github.com/repos/{repo}/tags?per_page=1", token)
    if isinstance(tags, list) and tags:
        return tags[0]["name"], "tag"
    return None


VERSION_RE = re.compile(r"(\d+(?:[.\-]\d+)*(?:[-+][0-9A-Za-z.]+)?)")


def normalize_version(value) -> str | None:
    """Strip vendor prefixes so `sox-14.4.2`, `rust-v0.180.0` and `14.4.2` compare equal."""
    if value in (None, "", "Unpinned"):
        return None
    match = VERSION_RE.search(str(value))
    return match.group(1) if match else None


def pin_sources() -> dict:
    if not PIN_SOURCES.exists():
        return {}
    return load_json(PIN_SOURCES).get("sources", {})


def resolve_latest(entry: dict, token: str | None, registry: dict | None = None):
    spec = (registry if registry is not None else pin_sources()).get(entry["id"])
    if spec:
        kind = spec.get("kind")
        if kind == "manual":
            return None, "manual"
        if kind == "github-release":
            return latest_github_release(spec["repo"], token, spec.get("pattern"))
        if kind == "github-tags":
            return latest_github_tags(spec["repo"], token, spec.get("pattern"))
        if kind == "unity-package":
            return latest_unity_package(spec["package"])
        if kind == "npm":
            return latest_npm(spec["package"])
        if kind == "pypi":
            return latest_pypi(spec["package"])
        return None
    method = entry.get("method")
    package = (entry.get("package_or_selection") or "").split(" ")[0].strip()
    if method == "npm" and package and not package[0].isupper():
        found = latest_npm(package)
        if found:
            return found
    if method in ("pip", "uvx") and package:
        found = latest_pypi(package)
        if found:
            return found
    return latest_github(entry.get("upstream") or "", token)


def cmd_pins(write: bool, strict: bool) -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    data = catalog()
    entries = [e for e in data["entries"] if (e.get("upstream") or "").startswith("http")]
    registry = pin_sources()
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(resolve_latest, e, token, registry): e for e in entries}
        for future in concurrent.futures.as_completed(futures):
            entry = futures[future]
            latest, source = future.result() or (None, "none")
            current = entry.get("observed_version")
            current_norm = normalize_version(current)
            latest_norm = normalize_version(latest)
            if source == "manual":
                status = "MANUAL"
            elif not latest_norm:
                status = "UNRESOLVED"
            elif current_norm is None:
                status = "UNPINNED"
            elif current_norm == latest_norm:
                status = "OK"
            else:
                status = "DRIFT"
            rows.append((entry["id"], current, f"{latest_norm} ({source})", status, entry, latest_norm, source))

    order = {"DRIFT": 0, "UNPINNED": 1, "UNRESOLVED": 2, "MANUAL": 3, "OK": 4}
    rows.sort(key=lambda r: (order[r[3]], r[0]))
    counts = {k: sum(1 for r in rows if r[3] == k) for k in order}
    print(f"pins: {counts['OK']} ok, {counts['DRIFT']} drift, {counts['UNPINNED']} unpinned, "
          f"{counts['UNRESOLVED']} unresolved, {counts['MANUAL']} declared manual")
    print(f"{'status':11} {'id':28} {'catalog':14} latest")
    for sid, current, latest, status, *_ in rows:
        if status in ("OK", "MANUAL"):
            continue
        print(f"{status:11} {sid:28} {str(current):14} {latest}")

    if write:
        # Only package-manager or release-tag values are written back. Both are
        # ordered by the vendor. Tag-list fallbacks and apt/engine entries need a
        # human decision, so they stay report-only.
        writable_methods = {"npm", "pip", "uvx", "release", "native-plugin"}
        writable_sources = {"npm", "pypi", "release", "github-release", "github-tags", "unity-package"}
        changed = 0
        for _, _, latest, status, entry, latest_norm, source in rows:
            overridden = entry["id"] in registry
            if status in ("DRIFT", "UNPINNED") and latest_norm and source in writable_sources \
                    and (overridden or entry.get("method") in writable_methods):
                if entry.get("observed_version") != latest_norm:
                    entry["observed_version"] = latest_norm
                    changed += 1
        if changed:
            CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"catalog.json: updated {changed} pin(s)")
            cmd_build(check_only=False)
        else:
            print("catalog.json: nothing to update")
        held = [r for r in rows if r[3] in ("DRIFT", "UNPINNED")
                and not (r[6] in writable_sources and r[4].get("method") in writable_methods)]
        if held:
            print(f"{len(held)} drift/unpinned entries need a human decision "
                  f"(apt, engine, tag-list or platform entries):")
            for sid, current, latest, status, entry, latest_norm, source in held:
                print(f"  {status:10} {sid:24} {str(current):12} -> {latest} "
                      f"[{entry.get('method')}]")

    if strict and (counts["DRIFT"] or counts["UNPINNED"]):
        return 1
    return 0


def cmd_links(fail_on_new: bool) -> int:
    allow = load_allowlist()
    targets = url_targets()
    results: list[tuple[str, int | str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        for result in pool.map(probe, targets):
            results.append(result)

    failed, tolerated = [], []
    for url, status in results:
        ok = isinstance(status, int) and 200 <= status < 400
        if ok:
            continue
        reason = next(
            (a.get("reason", "known block") for a in allow if re.search(a["pattern"], url)), None
        )
        if reason:
            tolerated.append((status, url, reason))
        else:
            failed.append((status, url))

    print(f"checked {len(targets)} urls: {len(targets) - len(failed) - len(tolerated)} ok, "
          f"{len(tolerated)} allowlisted, {len(failed)} broken")
    for status, url, reason in tolerated:
        print(f"  ALLOW {status} {url} ({reason})")
    for status, url in failed:
        print(f"  BROKEN {status} {url}")
    return 1 if failed and fail_on_new else 0


# --------------------------------------------------------------------------- main


def cmd_check() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    check_catalog(errors, warnings)
    check_manifest(errors)
    check_links_internal(errors)
    check_bilingual(errors)
    check_derived(errors)

    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}")
    if errors:
        print(f"\n{len(errors)} error(s)")
        return 1
    print("check: ok")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command", choices=["build", "check", "links", "pins"], nargs="?", default="check"
    )
    parser.add_argument(
        "--write", action="store_true", help="pins: write observed versions back to catalog.json"
    )
    parser.add_argument(
        "--strict", action="store_true", help="pins: exit 1 on drift or unpinned entries"
    )
    parser.add_argument(
        "--fail-on-new-only",
        action="store_true",
        help="links: report but do not fail (used for the scheduled job's first run)",
    )
    args = parser.parse_args()
    if args.command == "build":
        return cmd_build(check_only=False)
    if args.command == "links":
        return cmd_links(args.fail_on_new_only)
    if args.command == "pins":
        return cmd_pins(args.write, args.strict)
    return cmd_check()


if __name__ == "__main__":
    sys.exit(main())
