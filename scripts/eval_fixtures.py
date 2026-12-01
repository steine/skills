#!/usr/bin/env python3
"""Materialise the plugins an eval case composes with.

A case that declares `plugins:` in its frontmatter gets exactly those plugins:
the harness loads each entry and drops the plugin it was pointed at, so a case
that composes with another plugin lists its own one too. Every entry must be a
real directory inside the case dir — a shared copy or a symlink is refused — so
this copies each one in: the case's own plugin from this working tree, refreshed
on every run so it never lags an edit, and any other from the installed plugin
cache. On APFS the copies are clones: twelve of a
26MB plugin cost about 9MB of disk and a few seconds.

The copies are gitignored: they are someone else's plugin, pinned to whatever
version is installed here, and scripts/eval-fixtures.json records which.

Usage:
  python3 scripts/eval_fixtures.py          # refresh own copies, materialise the rest
  python3 scripts/eval_fixtures.py --clean  # remove every materialised copy
"""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path.home() / ".claude" / "plugins" / "cache"
STAMP = ROOT / "scripts" / "eval-fixtures.json"


def declared_plugins(prompt: Path) -> list[str]:
    text = prompt.read_text()
    if not text.startswith("---"):
        return []
    frontmatter = text.split("---", 2)[1]
    match = re.search(r"^plugins:\s*\[(.*?)\]\s*$", frontmatter, re.M)
    if not match:
        return []
    return [p.strip().strip("\"'") for p in match.group(1).split(",") if p.strip()]


def installed(name: str) -> tuple[Path, str] | None:
    """Newest installed copy of `name`, as (path, version)."""
    candidates = sorted(CACHE.glob(f"*/{name}/*"), key=lambda p: p.stat().st_mtime)
    if not candidates:
        return None
    newest = candidates[-1]
    manifest = newest / ".claude-plugin" / "plugin.json"
    version = newest.name
    if manifest.exists():
        version = json.loads(manifest.read_text()).get("version", version)
    return newest, version


# What a plugin contributes to a run. Everything else — node_modules, docs,
# lockfiles — stays out: the harness caps an eval directory at 20000 entries,
# and one dependency's node_modules across a dozen cases blows straight past it.
WANTED = (".claude-plugin", "skills", "commands", "agents", "hooks")


def clone(src: Path, dst: Path) -> None:
    """cp -Rc where the filesystem supports it, a plain copy where it doesn't."""
    dst.mkdir(parents=True)
    for name in WANTED:
        part = src / name
        if not part.exists():
            continue
        if subprocess.run(
            ["cp", "-Rc", str(part), str(dst / name)], capture_output=True
        ).returncode:
            shutil.copytree(part, dst / name)


def main() -> int:
    cases = sorted(ROOT.glob("plugins/*/evals/**/prompt.md"))
    clean = "--clean" in sys.argv
    pinned: dict[str, str] = {}
    made = removed = 0

    for prompt in cases:
        case = prompt.parent
        own = prompt.relative_to(ROOT).parts[1]
        for name in declared_plugins(prompt):
            target = case / name
            if clean:
                if target.is_dir():
                    shutil.rmtree(target)
                    removed += 1
                continue
            if name == own:
                if target.exists():
                    shutil.rmtree(target)
                clone(ROOT / "plugins" / own, target)
                made += 1
                continue
            found = installed(name)
            if found is None:
                print(f"error: {name} is not installed — `claude plugin install {name}` first")
                return 1
            src, version = found
            pinned[name] = version
            if target.exists():
                continue
            clone(src, target)
            made += 1
            print(f"{case.relative_to(ROOT)}: {name} {version}")

    if clean:
        STAMP.unlink(missing_ok=True)
        print(f"removed {removed} fixture(s)")
        return 0

    STAMP.write_text(json.dumps({"pinned": pinned}, indent=2) + "\n")
    print(f"{made} fixture(s) materialised, {len(cases)} case(s) checked")
    if pinned:
        print("pinned: " + ", ".join(f"{n} {v}" for n, v in sorted(pinned.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
