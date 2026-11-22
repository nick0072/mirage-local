# mirage-local

## Commands
- Install (offline): `.\setup.ps1`
- Run: `.\.venv\Scripts\python.exe mirage.py <image> [--text] [--out result.json]`
- Test all: `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`
- Test one file: `.\.venv\Scripts\python.exe -m unittest tests/test_offline.py`
- Lint/typecheck: none configured

## Gotchas
- Never call `cactus.Mirage()` without `weights=`: it contacts Hugging Face on every load.
- Never use the `cactus` CLI here: it sends telemetry unless `CACTUS_TELEMETRY=0`.
- `pip check` reports a missing `huggingface_hub`. That is intentional, do not install it.
- After replacing a vendored binary, update `SHA256SUMS` and `SOURCES.md`.
- Do not copy from `cactus-compute/engine`: different, restrictive license.

## Decisions
See `docs/adr/`.
