"""End-to-end tests: real model, real engine, Python networking blocked."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINES = ["CITY CAFE", "Invoice 4821", "Date 22/11/2026", "Tea 40.00", "Sandwich 120.00", "TOTAL 160.00"]

# Runs in a child process, because an audit hook cannot be removed once added.
# Attempts are recorded as well as blocked: the package swallows network errors.
GUARD = """
import json, runpy, sys
report, script, *args = sys.argv[1:]
attempts = []
def hook(event, _):
    if event in ("socket.connect", "socket.getaddrinfo", "socket.gethostbyname", "socket.sendto"):
        attempts.append(event)
        raise RuntimeError("network blocked")
sys.addaudithook(hook)
sys.argv = [script, *args]
try:
    runpy.run_path(script, run_name="__main__")
finally:
    with open(report, "w") as out:
        json.dump({"attempts": attempts, "hub": "huggingface_hub" in sys.modules}, out)
"""


class OfflineTest(unittest.TestCase):
    def setUp(self):
        from PIL import Image, ImageDraw, ImageFont

        temp = tempfile.TemporaryDirectory(prefix="mirage test ")
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.image = self.dir / "receipt é.png"
        image = Image.new("RGB", (900, 600), "white")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype("arial.ttf", 44)
        for i, line in enumerate(LINES):
            draw.text((50, 40 + i * 85), line, fill="black", font=font)
        image.save(self.image)

    def run_cli(self, *args):
        report = self.dir / "network.json"
        # Telemetry is switched on here to prove the script overrides it.
        env = {**os.environ, "CACTUS_TELEMETRY": "1"}
        for name in ("CI", "DO_NOT_TRACK", "CACTUS_LIB_PATH", "CACTUS_MIRAGE_WEIGHTS"):
            env.pop(name, None)
        done = subprocess.run(
            [sys.executable, "-c", GUARD, str(report), str(ROOT / "mirage.py"), *map(str, args)],
            cwd=self.dir, env=env, capture_output=True, encoding="utf-8", timeout=120,
        )
        self.assertEqual(json.loads(report.read_text()), {"attempts": [], "hub": False})
        return done

    def test_reads_text(self):
        done = self.run_cli(self.image, "--text")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual([t["string"] for t in json.loads(done.stdout)["text"]], LINES)

    def test_full_result(self):
        done = self.run_cli(self.image)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertLessEqual({"scene", "objects", "text"}, json.loads(done.stdout).keys())

    def test_writes_file(self):
        out = self.dir / "out.json"
        done = self.run_cli(self.image, "--text", "--out", out)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(len(json.loads(out.read_text(encoding="utf-8"))["text"]), len(LINES))

    def test_missing_image(self):
        done = self.run_cli(self.dir / "none.jpg")
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("cannot read", done.stderr)
        self.assertNotIn("Traceback", done.stderr)


if __name__ == "__main__":
    unittest.main()
