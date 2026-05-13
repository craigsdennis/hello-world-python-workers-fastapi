# AGENTS.md

Cloudflare Python Worker with FastAPI. Reference the official docs at <https://developers.cloudflare.com/workers/languages/python/packages/fastapi/>.

## Architecture

- The Worker must expose a `WorkerEntrypoint` subclass with a `fetch(self, request)` method.
- FastAPI is mounted via the built-in ASGI adapter: `asgi.fetch(app, request.js_object, self.env)`.
- The FastAPI `Request` object exposes the Workers `env` via `req.scope["env"]`.

## Key pattern (non-obvious)

```python
from workers import WorkerEntrypoint
from fastapi import FastAPI, Request

app = FastAPI()

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        import asgi
        return await asgi.fetch(app, request.js_object, self.env)
```

Note: The official docs show `request` instead of `request.js_object`, but the [working examples](https://github.com/cloudflare/python-workers-examples/blob/main/03-fastapi/src/worker.py) use `request.js_object`.

## Commands

- `npm run dev` or `uv run pywrangler dev` — start local dev server.
- `npm run deploy` or `uv run pywrangler deploy` — deploy to Cloudflare.

## Environment

- Python dependencies are declared in `pyproject.toml`.
- The Workers runtime manages the ASGI server; do **not** bring your own (uvicorn, hypercorn, etc.).
- Use `req.scope["env"]` to access bindings and environment variables inside FastAPI handlers.

## Notes

- Always check the latest docs at the URL above; the Python Workers platform is evolving quickly.
- Do not use blocking I/O in FastAPI handlers; the runtime is async-only.
