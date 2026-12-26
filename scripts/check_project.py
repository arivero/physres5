#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "AGENTS.md",
    "PROJECT_BRIEF.md",
    "OPEN_ISSUES.md",
    "manuscript/main.tex",
    "manuscript/references.bib",
    "calculations/devries_spectrum.py",
    "context/source_inventory.md",
]


def main() -> int:
    missing = [p for p in REQUIRED if not (ROOT / p).exists()]
    if missing:
        print("Missing required files:")
        for p in missing:
            print(f" - {p}")
        return 1

    # The manuscript puts its citations and manual bibliography in inputs.
    folder = ROOT / "manuscript"

    def source(name: str | Path) -> str:
        text = (folder / name).read_text(encoding="utf-8")
        return re.sub(r"(?<!\\)%.*", "", text)

    main_tex = source("main.tex")
    inputs = re.findall(r"\\input\{([^}]+)\}", main_tex)
    text = "\n".join([main_tex, *(source(Path(name).with_suffix(".tex")) for name in inputs)])
    cited = {key.strip() for group in re.findall(r"\\cite\{([^}]+)\}", text)
             for key in group.split(",")}
    if not cited:
        print("No manuscript citations found. Check the input list.")
        return 1
    for name, keys in (
        ("references.bib", re.findall(r"@[A-Za-z]+\{([^,]+),", source("references.bib"))),
        ("manual bibliography", re.findall(r"\\bibitem\{([^}]+)\}", text)),
    ):
        missing_keys = cited.difference(keys)
        if missing_keys:
            print(f"Cited keys missing from {name}: {', '.join(sorted(missing_keys))}")
            return 1
    print(f"Project sanity check passed for {len(cited)} citation keys.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
