#!/usr/bin/env python3
"""
Compile scripts/resume.typ into public/Abhay-Sharma-Resume.pdf using Typst.

Works with:
  1. A system `typst` CLI on PATH, OR
  2. The `typst` Python package in the current interpreter, OR
  3. `uv run --offline --with typst` (falling back to online if not yet cached).

Run anytime from the repo root:
    python3 scripts/generate-resume-pdf.py
"""

from pathlib import Path
import shutil
import subprocess
import sys


def compile_resume(src: Path, out: Path) -> None:
    if not src.exists():
        raise FileNotFoundError(f"Typst source not found: {src}")
    out.parent.mkdir(parents=True, exist_ok=True)

    # 1. Prefer system typst CLI if available
    typst_cli = shutil.which("typst")
    if typst_cli:
        subprocess.run([typst_cli, "compile", str(src), str(out)], check=True)
        return

    # 2. Try importing typst directly in the current Python environment
    try:
        import typst  # type: ignore

        typst.compile(str(src), output=str(out))
        return
    except ImportError:
        pass

    # 3. Fall back to uv-managed typst Python package (offline first)
    uv_cli = shutil.which("uv")
    if not uv_cli:
        raise RuntimeError(
            "Typst compiler not found. Install `typst`, `pip install typst`, or `uv`."
        )

    inline_py = (
        f"import typst; typst.compile({str(src)!r}, output={str(out)!r})"
    )
    res = subprocess.run(
        [uv_cli, "run", "--offline", "--with", "typst", "python3", "-c", inline_py],
        check=False,
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        # Only retry online when uv itself couldn't resolve the cached package
        if "TypstError" in res.stderr:
            sys.stderr.write(res.stderr)
            raise SystemExit(res.returncode)
        subprocess.run(
            [uv_cli, "run", "--with", "typst", "python3", "-c", inline_py],
            check=True,
        )


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    src = root / "scripts" / "resume.typ"
    out = root / "public" / "Abhay-Sharma-Resume.pdf"
    compile_resume(src, out)
    size = out.stat().st_size
    print(f"Compiled {src.relative_to(root)} -> {out} ({size} bytes)")


if __name__ == "__main__":
    main()
