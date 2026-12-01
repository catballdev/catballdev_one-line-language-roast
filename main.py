"""Write the competition entry to the grader's output directory.

This module reads a single-line roast from `line.txt` located next to
this file and writes it unchanged to ``entry.txt`` inside the directory
specified by the MAKEFUN_OUTPUT_DIR environment variable (default ``/output``).

Requirements met:
- deterministic output
- explicit path resolution using Path(__file__)
- written files are UTF-8 and world-readable (0644) when possible
"""

from pathlib import Path
import os


def main() -> None:
    # Resolve the source path relative to this file so the grader can run
    # main.py from any working directory.
    src = Path(__file__).resolve().parent / "line.txt"
    text = src.read_text(encoding="utf-8")

    # Output directory is taken from the environment, with a stable default
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    # Write the exact UTF-8 bytes of the input file to entry.txt
    out_path = out_dir / "entry.txt"
    data = text.encode("utf-8")
    with out_path.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

    # Ensure the file is world-readable where the platform allows it.
    try:
        out_path.chmod(0o644)
    except OSError:
        # If chmod is not permitted, ignore; behavior is best-effort only.
        pass


if __name__ == "__main__":
    main()
