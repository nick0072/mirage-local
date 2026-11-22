# Sources

Vendored unmodified on 2026-11-22. File hashes are in `SHA256SUMS`, which `setup.ps1` checks.

| File | Origin | License |
|---|---|---|
| `models/mirage.cact` | [Cactus-Compute/mirage](https://huggingface.co/Cactus-Compute/mirage/tree/76c1e9e53381aca8fc3843c636216c96ff220122) at `76c1e9e5` | Apache-2.0 (declared on the model card) |
| `runtime/libcactus.dll` | `cactus_runtime-4.1.4-py3-none-win_amd64.whl` from [Cactus-Compute/cactus](https://huggingface.co/Cactus-Compute/cactus/tree/f4ab2741203a282c6e7b89983de2b5e5b2e805a8/releases/4.1.4) at `f4ab2741` | Apache-2.0 (`LICENSE`, shipped with that release) |
| `wheels/cactus_compute-4.2.6-*.whl` | [PyPI](https://pypi.org/project/cactus-compute/4.2.6/) | Apache-2.0 (`LICENSE`) |
| `wheels/pillow-13.0.0-*.whl` | [PyPI](https://pypi.org/project/pillow/13.0.0/) | MIT-CMU and bundled notices (`licenses/PILLOW-LICENSE.txt`) |

The engine wheel's SHA-256 was `76f21737d93a5246afe2bfee65a5a338df35217cb6258c7aa9cc747e6ea2bb73`,
matching the release manifest that cactus-compute 4.2.6 pins.

Nothing here comes from the separate `github.com/cactus-compute/engine` repository, whose license
restricts commercial use.
