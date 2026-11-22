# 0001: Vendor Mirage for offline use

Date: 2026-11-22. Status: accepted.

## Context

Mirage should run locally with no hosting or cloud, and be kept in git. The stock
`pip install cactus-compute` route:

- downloads the engine and weights on first use;
- calls Hugging Face on each load with default weights, even if cached (`fetch._register_download`);
- sends telemetry by default from the CLI and the non-Mirage APIs.

`CACTUS_MIRAGE_WEIGHTS` alone is not a fix: `fetch_weights` imports `huggingface_hub` before it
reads that variable.

## Decision

- Commit the pinned weights, engine DLL and wheels as normal git files. The largest is 21.6 MB,
  under GitHub's 100 MB limit, so no LFS.
- `mirage.py` passes `weights=` explicitly, sets `CACTUS_LIB_PATH` and forces `CACTUS_TELEMETRY=0`.
- Install with `--no-index --no-deps`, so `huggingface_hub` is absent.
- Keep the repo private.

## Alternatives

- Plain pip install: not offline, and not backed up in git.
- Docker or a local server: extra weight, and hosting is not wanted.
- Distilling or reverse engineering: unnecessary, as the weights are openly licensed.
- `mirage.safetensors` (216 MB): not needed for inference.

## Consequences

- Windows x64 and Python 3.12 only, until more wheels and engines are vendored.
- Updates are manual, and each binary update grows git history by up to about 30 MB.
- "Offline" is tested at the Python socket level. The DLL is native code: its imports and strings
  showed no networking, but it was not traced at the OS level.
