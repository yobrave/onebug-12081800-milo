import os
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
raw = (here / "entry.txt").read_bytes()
text = raw.decode("utf-8")
chars = len(" ".join(text.split()))
limit = 1000
if chars < 1 or chars > limit:
    sys.exit(f"entry size {chars} outside 1..{limit}")
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(text, encoding="utf-8", newline="\n")
receipt = {"formula": "milo-rain-lantern", "bytes": len(raw), "chars": chars, "ok": True}
print(receipt)
