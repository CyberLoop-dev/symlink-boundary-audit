from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Iterable

def scan(root: Path, max_depth: int | None = None) -> list[dict[str, str]]:
    root = root.resolve(strict=True)
    findings: list[dict[str, str]] = []
    stack: list[tuple[Path, int]] = [(root, 0)]
    while stack:
        folder, depth = stack.pop()
        if max_depth is not None and depth > max_depth:
            continue
        try:
            entries = list(os.scandir(folder))
        except OSError as exc:
            findings.append({"path": str(folder), "status": "unreadable", "detail": str(exc)})
            continue
        for entry in entries:
            path = Path(entry.path)
            try:
                if entry.is_symlink():
                    try:
                        resolved = path.resolve(strict=True)
                    except FileNotFoundError:
                        findings.append({"path": str(path.relative_to(root)), "status": "broken", "detail": "Target does not exist."})
                    except (RuntimeError, OSError) as exc:
                        findings.append({"path": str(path.relative_to(root)), "status": "loop-or-error", "detail": str(exc)})
                    else:
                        try:
                            resolved.relative_to(root)
                            status = "inside"
                            detail = str(resolved)
                        except ValueError:
                            status = "escape"
                            detail = str(resolved)
                        findings.append({"path": str(path.relative_to(root)), "status": status, "detail": detail})
                elif entry.is_dir(follow_symlinks=False):
                    stack.append((path, depth + 1))
            except OSError as exc:
                findings.append({"path": str(path.relative_to(root)), "status": "error", "detail": str(exc)})
    return findings

def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect symbolic links without following directory symlinks.")
    parser.add_argument("root", type=Path)
    parser.add_argument("--max-depth", type=int)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        findings = scan(args.root, args.max_depth)
    except (OSError, RuntimeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for item in findings:
            print(f"{item['status'].upper():14} {item['path']} — {item['detail']}")
        print(f"\n{len(findings)} symbolic-link findings")
    return 1 if any(item["status"] in {"broken", "escape", "loop-or-error", "error", "unreadable"} for item in findings) else 0

if __name__ == "__main__":
    raise SystemExit(main())
