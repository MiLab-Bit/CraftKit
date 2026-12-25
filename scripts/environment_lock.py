"""Selection snapshot, not a verified installed environment lock."""
import argparse
import hashlib
import json
from pathlib import Path
if __package__:
    from .capabilities import resolve, ROOT
else:
    from capabilities import resolve, ROOT

def snapshot(raw, ids):
    entries = resolve(json.loads(raw)["entries"], ids)
    return {"schema_version": 1, "catalog_sha256": hashlib.sha256(raw).hexdigest(),
            "requested": list(dict.fromkeys(ids)), "entries": entries,
            "installed_environment": "unverified"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["lock", "verify"])
    p.add_argument("values", nargs="+")
    a = p.parse_args()
    try:
        raw = (ROOT / "catalog.json").read_bytes()
        if a.command == "lock":
            print(json.dumps(snapshot(raw, a.values), ensure_ascii=False, sort_keys=True, indent=2))
        else:
            if len(a.values) != 1:
                raise ValueError("verify requires one snapshot path")
            expected = json.loads(Path(a.values[0]).read_text())
            actual = snapshot(raw, expected["requested"])
            if actual != expected:
                raise ValueError("selection snapshot drift")
            print(json.dumps({"valid": True, "installed_environment": "unverified"}))
        return 0
    except (ValueError, KeyError, TypeError, OSError) as exc:
        p.exit(1, str(exc) + "\n")

if __name__ == "__main__":
    raise SystemExit(main())
