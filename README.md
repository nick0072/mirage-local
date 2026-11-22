# mirage-local

A self-contained, offline copy of [Cactus Compute's Mirage](https://cactuscompute.com/blog/mirage) vision model for Windows. Give it an image and it prints JSON (text, objects, masks, scene). Everything it needs is in this repo: no server, account, API key or download.

## Set up

Needs Windows x64 and 64-bit Python 3.12 (with the `py` launcher).

```powershell
.\setup.ps1
```

## Run

```powershell
.\.venv\Scripts\python.exe mirage.py C:\path\to\photo.jpg                    # everything
.\.venv\Scripts\python.exe mirage.py C:\path\to\photo.jpg --text             # text only
.\.venv\Scripts\python.exe mirage.py C:\path\to\photo.jpg --out result.json  # save to a file
```

From your own Python code, using this repo's `.venv`:

```python
import sys
sys.path.insert(0, r"C:\path\to\mirage-local")
import mirage

model = mirage.load()  # load once, reuse for every image
result = model.describe("photo.jpg", sections=["text"])
```

Boxes are `[x1, y1, x2, y2]` on a 0-1000 scale, whatever the image size.

## How good is it?

A small smoke test on 2026-11-22 (Core Ultra 9 185H, CPU), not a benchmark.

Text, six generated receipt lines, exact matches:

| Input | Correct | Time |
|---|---|---|
| Clean | 6/6 | 0.9 s |
| Tall receipt | 6/6 | 0.9 s |
| Dim | 6/6 | 1.6 s |
| Tilted 5 degrees | 5/6 | 1.0 s |
| 28 px text on a 1080p image | 4/6 | 1.9 s |
| 16 px text on a 1080p image | 2/6 | 1.7 s |
| Rotated 90 degrees | 0/6 | 2.6 s |
| Hindi | unreadable (Latin script only) | - |

Five COCO val2017 photos, full description, 2.5-3.8 s each:

| Photo | Got right | Got wrong |
|---|---|---|
| 39769, cats on a sofa | blanket | both cats called **dogs**, remotes called tags |
| 397133, kitchen | lamps, plant | called it a bar, **missed the cook** |
| 87038, skate park | crowd, building, some sign text | **missed the skateboarder and the bike** |
| 252219, street | people, much of the sign text | one of three people only weakly detected, text cut up |
| 724, upside-down stop sign | stop sign, street, trees | read STOP as `dO1S`, too many cars |

Use it for upright, reasonably large printed text. Check anything else before relying on it. `extract()` (form filling) also failed the one classification it was tried on.

## Test

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Origins and licenses: [SOURCES.md](SOURCES.md).
