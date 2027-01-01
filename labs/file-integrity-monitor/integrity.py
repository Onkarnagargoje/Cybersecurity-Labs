"""Generate and compare SHA-256 manifests inside an authorized test directory."""
import argparse
import hashlib
import json
from pathlib import Path

def manifest(root):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Provide an actual authorized test directory")
    output = {}
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file():
            continue
        # Avoid hashing files reached through symlinked parent directories.
        if any((root / parent).is_symlink() for parent in p.relative_to(root).parents):
            continue
        digest = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                digest.update(chunk)
        output[p.relative_to(root).as_posix()] = digest.hexdigest()
    return output

def compare(before, after):
    old, new = set(before), set(after)
    return {"added": sorted(new-old), "removed": sorted(old-new),
            "changed": sorted(k for k in old & new if before[k] != after[k])}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="mode", required=True)
    b = s.add_parser("baseline")
    b.add_argument("directory")
    c = s.add_parser("compare")
    c.add_argument("baseline")
    c.add_argument("directory")
    args = p.parse_args()
    if args.mode == "baseline":
        print(json.dumps(manifest(args.directory), indent=2))
    else:
        before = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
        print(json.dumps(compare(before, manifest(args.directory)), indent=2))

if __name__ == "__main__":
    main()
