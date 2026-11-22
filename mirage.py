"""Run Mirage locally and offline.

    python mirage.py photo.jpg [--text] [--out result.json]

From other code:

    import mirage
    result = mirage.load().describe("photo.jpg")
"""

import argparse
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEIGHTS = ROOT / "models" / "mirage.cact"
ENGINE = ROOT / "runtime" / "libcactus.dll"


def load():
    for path in (WEIGHTS, ENGINE):
        if not path.is_file():
            raise FileNotFoundError(f"missing {path}")
    # Assign, don't setdefault: an inherited value must not turn the network back on.
    os.environ["CACTUS_TELEMETRY"] = "0"
    os.environ["CACTUS_LIB_PATH"] = str(ENGINE)
    import cactus

    # Always pass weights. Without it the package contacts Hugging Face on every load.
    return cactus.Mirage(weights=WEIGHTS)


def main():
    parser = argparse.ArgumentParser(description="Describe an image with Mirage, offline.")
    parser.add_argument("image", type=Path)
    parser.add_argument("--text", action="store_true", help="only read the text")
    parser.add_argument("--out", type=Path, help="write the JSON to this file")
    args = parser.parse_args()

    options = {"sections": ["text"]} if args.text else {}
    model = load()
    try:
        result = model.describe(args.image, **options)
    except OSError as error:
        parser.exit(1, f"cannot read {args.image}: {error}\n")

    output = json.dumps(result, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(output + "\n", encoding="utf-8")
    else:
        # UTF-8, so non-English text survives a cp1252 console or pipe.
        with open(1, "w", encoding="utf-8", closefd=False) as stdout:
            print(output, file=stdout)


if __name__ == "__main__":
    main()
