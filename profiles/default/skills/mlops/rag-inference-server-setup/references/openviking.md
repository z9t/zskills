# OpenViking Setup Notes

OpenViking is Volcengine's RAG server with vector search, embedding, VLM components, and an OpenAI-compatible API.

## Prerequisites

- Rust toolchain (`cargo`, `rustc`) for `ragfs-python`.
- `maturin` for Python/Rust wheel builds.
- Python 3.10+.

Install from repo:

```bash
git clone https://github.com/volcengine/OpenViking.git
cd OpenViking
pip install -e ".[server]"
```

## macOS RAGFS build pitfall

Raw `cargo build` can fail on macOS arm64 with Python framework linker errors such as unresolved `__Py_NoneStruct`. Build via maturin instead:

```bash
cd crates/ragfs-python
maturin build --release
pip install ../target/wheels/ragfs_python-*.whl
```

## Config

Config file: `~/.openviking/ov.conf`.

Minimal storage:

```json
{
  "storage": {
    "workspace": "/path/to/data",
    "agfs": {"backend": "local"},
    "vectordb": {"backend": "local"}
  }
}
```

Embedding and VLM providers need explicit provider/model/base/key fields. The embedding section may require `api_key` directly in config even when VLM routing can read environment variables.

MiniMax-specific quirk from prior sessions: `api.minimax.chat` can reject `sk-cp-` keys; use `api.minimax.io` for those keys.

## Run and probe

```bash
openviking-server --config ~/.openviking/ov.conf --host 127.0.0.1 --port 1933
curl http://127.0.0.1:1933/health
curl http://127.0.0.1:1933/ready
```

`/ready` probes embedding each call. If a provider rate-limits, repeated readiness checks can keep showing the cached/rate-limit error; wait before retrying.

## Failure interpretation

- `ragfs_python native library is not available`: build/install the wheel with maturin.
- Server exits during lifespan startup: fix the storage/native binding first.
- Embedding validation complains about missing key: put `api_key` in the embedding config section.
- Provider returns auth/key-shape error: verify base URL matches the key type.
