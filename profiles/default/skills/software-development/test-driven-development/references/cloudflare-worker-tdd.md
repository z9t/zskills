# Cloudflare Worker TDD notes

Use this when adding a TypeScript Cloudflare Worker API backed by Workers KV.

## Fast local test pattern

Import the Worker module directly and call its `fetch` handler with synthetic `Request` objects and a small in-memory KV test double. This keeps route tests fast and avoids needing Wrangler credentials.

```ts
import worker, { type Env } from "../src/index";

class MemoryKV {
  private data = new Map<string, { value: string }>();

  async get(key: string, type?: unknown): Promise<any> {
    const entry = this.data.get(key);
    if (!entry) return null;
    if (type === "json") return JSON.parse(entry.value);
    return entry.value;
  }

  async put(key: string, value: string): Promise<void> {
    this.data.set(key, { value });
  }

  async delete(key: string): Promise<void> {
    this.data.delete(key);
  }

  async list(options?: KVNamespaceListOptions): Promise<KVNamespaceListResult<unknown, string>> {
    const prefix = options?.prefix ?? "";
    return {
      keys: [...this.data.keys()]
        .filter((name) => name.startsWith(prefix))
        .sort()
        .map((name) => ({ name })),
      list_complete: true,
      cacheStatus: null,
    };
  }
}

const env = (): Env => ({
  SERVICE_REGISTER: new MemoryKV() as unknown as KVNamespace,
  DNSDISH_TOKEN: "test-token",
});

async function fetchWorker(path: string, init: RequestInit = {}, bindings = env()) {
  return worker.fetch(new Request(`https://example.test${path}`, init), bindings);
}
```

## Behaviors worth covering first

For KV-backed JSON APIs, write failing tests for:
- auth requirements by route/method
- upsert canonicalisation, including route parameters overriding body identity
- list/filter/fetch behavior
- validation errors with clear 4xx messages
- delete updating the index/list view
- secondary state records such as kill requests or jobs, including latest-status lookup
- HTML view and `Accept: application/json` fallback if the Worker renders a status page

## Pitfalls

- Vitest is not Jest: do not pass `--runInBand`; use `vitest run` or configure Vitest concurrency explicitly.
- If the fake KV `list()` ignores the `prefix` option, status lookups may accidentally read unrelated service keys and tests can fail misleadingly.
- Workers `fetch` handlers typed as module workers usually take `(request, env)` in direct tests; do not add a third `ExecutionContext` argument unless the exported signature actually accepts it.
- Wrangler dry-run/build can create `dist/`; local installs create `node_modules/`. Ensure project `.gitignore` excludes these before final status checks.
- `npm audit fix --force` may downgrade Wrangler; prefer an `overrides` pin for vulnerable transitive packages when it keeps the current Wrangler major working.

## Verification loop

```bash
npm ci
npm test
npm run typecheck
npm run build   # e.g. wrangler deploy --dry-run --outdir dist
npm audit --omit=optional --audit-level=moderate
```
