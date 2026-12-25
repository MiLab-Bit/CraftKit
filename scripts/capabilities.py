"""Read-only catalog query and exact-ID selection. Never installs tools."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def resolve(entries, ids):
    index = {}
    for entry in entries:
        key = entry["id"]
        if key in index:
            raise ValueError("duplicate catalog ID: " + key)
        index[key] = entry
    missing = sorted(set(ids) - index.keys())
    if missing:
        raise ValueError("unknown IDs: " + ", ".join(missing))
    selected = []
    active = set()
    done = set()
    def visit(key):
        if key in active:
            raise ValueError("dependency cycle: " + key)
        if key in done:
            return
        if key not in index:
            raise ValueError("unknown dependency: " + key)
        active.add(key)
        for dep in index[key].get("requires", []):
            visit(dep)
        active.remove(key)
        done.add(key)
        selected.append(key)
    for key in ids:
        visit(key)
    for key in selected:
        conflicts = set(index[key].get("conflicts", [])) & done
        if conflicts:
            raise ValueError("conflict: " + key + " / " + ", ".join(sorted(conflicts)))
    if {"context-mode", "rtk"} <= set(selected):
        raise ValueError("overlapping output hooks require explicit separate review")
    return [index[key] for key in selected]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["search", "resolve"])
    p.add_argument("terms", nargs="+")
    a = p.parse_args()
    try:
        raw = (ROOT / "catalog.json").read_bytes()
        entries = json.loads(raw)["entries"]
        if a.command == "resolve":
            result = resolve(entries, a.terms)
        else:
            result = [e for e in entries if all(t.casefold() in json.dumps(e, ensure_ascii=False).casefold() for t in a.terms)]
        print(json.dumps({"catalog_sha256": hashlib.sha256(raw).hexdigest(), "availability": "unverified", "entries": result}, ensure_ascii=False))
        return 0
    except (ValueError, KeyError, OSError) as exc:
        p.exit(1, str(exc) + "\n")

if __name__ == "__main__":
    raise SystemExit(main())
