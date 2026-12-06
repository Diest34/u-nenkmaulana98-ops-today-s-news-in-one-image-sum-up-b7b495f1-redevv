#!/usr/bin/env python3
"""Local test suite for the 6 December 2026 news front page entry.

Run from the repository root:  python3 test_entry.py

Checks:
  1. main.py runs and writes a valid PNG to the requested path.
  2. Gate limits: at most 1024x1024 pixels, at most 1 MiB.
  3. Determinism: two runs write byte-identical files.
  4. The drawn output matches the committed entry.png exactly.
  5. No-Pillow fallback (grader simulation): with PIL import blocked,
     a read-only repo copy, CWD=/, and python3 -P -s, main.py still
     exits 0 and writes /output/entry.png identical to entry.png.
  6. Every story on the page names its source and the date 6 December
     2026 (checked against the STORIES data in main.py).
"""

import hashlib
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = HERE / "main.py"
ENTRY = HERE / "entry.png"

MAX_BYTES = 1_048_576
MAX_DIM = 1024

PASS = 0


def check(name, ok, detail=""):
    global PASS
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))
    if ok:
        PASS += 1
    else:
        raise AssertionError(f"{name}: {detail}")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run_main(args, cwd=None, env=None):
    merged = dict(os.environ)
    if env:
        merged.update(env)
    return subprocess.run(
        [sys.executable, str(MAIN)] + [str(a) for a in args],
        cwd=str(cwd) if cwd else None,
        env=merged,
        capture_output=True,
        text=True,
        timeout=120,
    )


def main():
    from PIL import Image

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # 1. main.py runs and writes a valid PNG.
        out1 = tmp / "out1.png"
        r = run_main([out1])
        check("main.py exits 0", r.returncode == 0, r.stderr.strip()[:200])
        check("output file exists", out1.is_file())
        im = Image.open(out1)
        check("output is PNG", im.format == "PNG")

        # 2. Gate limits.
        check("width <= 1024", im.width <= MAX_DIM, f"{im.width}")
        check("height <= 1024", im.height <= MAX_DIM, f"{im.height}")
        size = out1.stat().st_size
        check("bytes <= 1 MiB", size <= MAX_BYTES, f"{size} bytes")

        # 3. Determinism: two runs, byte-identical.
        out2 = tmp / "out2.png"
        r2 = run_main([out2])
        check("second run exits 0", r2.returncode == 0)
        check("two runs byte-identical",
              sha256(out1) == sha256(out2), sha256(out1)[:16])

        # 4. Drawn output matches the committed entry.png.
        check("committed entry.png exists", ENTRY.is_file())
        check("output == committed entry.png",
              sha256(out1) == sha256(ENTRY),
              f"drawn {sha256(out1)[:16]} vs committed {sha256(ENTRY)[:16]}")

        # 5. No-Pillow fallback (grader simulation).
        sim = tmp / "grader-sim"
        repo_copy = sim / "repo"
        shutil.copytree(HERE, repo_copy, ignore=shutil.ignore_patterns(
            "__pycache__", ".git"))
        # Read-only repo copy, like the grader's snapshot.
        for p in repo_copy.rglob("*"):
            if p.is_file():
                p.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
        block_dir = sim / "block-pil"
        block_dir.mkdir()
        (block_dir / "PIL.py").write_text(
            'raise ImportError("Pillow blocked for grader simulation")\n')
        out_dir = sim / "output"
        out_dir.mkdir()
        env = {"PYTHONPATH": str(block_dir)}
        r3 = subprocess.run(
            [sys.executable, "-P", "-s",
             str(repo_copy / "main.py"),
             str(out_dir / "entry.png")],
            cwd="/", env={**os.environ, **env},
            capture_output=True, text=True, timeout=120)
        check("fallback run exits 0 (no Pillow, CWD=/)",
              r3.returncode == 0, (r3.stdout + r3.stderr).strip()[:200])
        fb = out_dir / "entry.png"
        check("fallback writes entry.png", fb.is_file())
        check("fallback output == committed entry.png",
              sha256(fb) == sha256(ENTRY),
              f"fallback {sha256(fb)[:16]}")

        # 6. Every story names a source and the date 6 December 2026.
        sys.path.insert(0, str(HERE))
        import main as entry_mod
        stories = dict(entry_mod.STORIES)
        stories["strip_left"] = entry_mod.STRIP_LEFT
        stories["strip_right"] = entry_mod.STRIP_RIGHT
        for key, story in stories.items():
            src = story["source"]
            check(f"story {key} names source + 6 December 2026",
                  "6 December 2026" in src and len(src) > len("6 December 2026"),
                  src)

    print(f"\n{PASS} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
