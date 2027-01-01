#!/usr/bin/env python3
"""Resolve known fork/upstream merge conflicts during auto-sync.

Allowed conflicts only:
- README.md and .github/workflows/release.yml: keep ours (Chinese README /
  fork release adaptations: ubuntu runners, telemetry off, fixed signing).
- app/src/main/res/values-zh-rCN/*.xml: upstream now ships its own Simplified
  Chinese. Keep the fork wording where the English source is unchanged since
  the fork's base, take upstream wording where English changed or is new
  (keeps format arguments aligned), drop keys English no longer has.
Any other conflict: exit 2 so the workflow reports it instead of guessing.

Usage: resolve_sync_conflicts.py <upstream_tag>
Run inside the conflicted merge working tree; stages resolved files.
"""
import re
import subprocess
import sys

ZH_PREFIX = "app/src/main/res/values-zh-rCN/"
KEEP_OURS = {"README.md", ".github/workflows/release.yml"}
ELEM = re.compile(
    r'<(string|plurals|string-array)\b[^>]*\bname="([^"]+)"[^>]*(?:/>|>.*?</\1>)',
    re.S,
)


def git(*args, check=True):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r


def show(ref):
    r = git("show", ref, check=False)
    return r.stdout if r.returncode == 0 else None


def elements(xml):
    """(tag, name) -> raw element text, preserving original markup."""
    if not xml:
        return {}
    return {(m.group(1), m.group(2)): m.group(0) for m in ELEM.finditer(xml)}


def resolve_zh(path, upstream_tag):
    ours = elements(show(f":2:{path}"))
    theirs = elements(show(f":3:{path}"))
    base_file = path.replace("values-zh-rCN", "values")
    en_old = elements(show(f"HEAD:{base_file}"))
    en_new = elements(show(f"{upstream_tag}:{base_file}"))
    # Order: fork order first (minimal diff), then upstream-only keys.
    keys = list(ours) + [k for k in theirs if k not in ours]
    picked, kept, took, dropped = [], 0, 0, 0
    for k in keys:
        if en_new and k not in en_new:
            dropped += 1
            continue
        if k in ours and en_old.get(k) is not None and en_old.get(k) == en_new.get(k):
            picked.append(ours[k]); kept += 1
        elif k in theirs:
            picked.append(theirs[k]); took += 1
        else:
            picked.append(ours[k]); kept += 1
    header = '<?xml version="1.0" encoding="utf-8"?>\n'
    body = "\n".join("    " + e.replace("\n", "\n    ") if "\n" in e else "    " + e
                     for e in picked)
    ns = ' xmlns:tools="http://schemas.android.com/tools"' if "tools:" in body else ""
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{header}<resources{ns}>\n{body}\n</resources>\n")
    print(f"{path}: kept-fork={kept} took-upstream={took} dropped-stale={dropped}")


def main():
    upstream_tag = sys.argv[1]
    conflicts = git("diff", "--name-only", "--diff-filter=U").stdout.split()
    unknown = [c for c in conflicts
               if c not in KEEP_OURS and not (c.startswith(ZH_PREFIX) and c.endswith(".xml"))]
    if unknown:
        print("Unresolvable conflicts:", *unknown, sep="\n  ")
        return 2
    for path in conflicts:
        if path in KEEP_OURS:
            git("checkout", "--ours", "--", path)
            print(f"{path}: kept ours")
        else:
            resolve_zh(path, upstream_tag)
        git("add", "--", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
