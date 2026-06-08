# Edge Routing Configuration

This repository contains a small subset of routing infrastructure for an
inference gateway. The gateway receives HTTP requests from application services
and forwards them to one of several model-serving upstream pools.

The configuration is intentionally small enough to review in one sitting:

- `ansible/playbooks/proxy.yml` deploys the proxy configuration.
- `ansible/playbooks/files/nginx/301-inference-proxy.conf` defines the nginx
  upstreams and request routing.
- `tests/` contains lightweight tests for helper code used by the deployment.

## Operational context

- `model-small` serves low-latency requests.
- `model-large` serves high-cost requests that should stay sticky per route key.
- The old fallback backend is still available while the new upstream pool is
  being rolled out.
- Changes must preserve existing application request paths.

## Local checks

```bash
uv run pytest
uv run ruff check .
```

To validate the nginx config in a container:

```bash
docker run --rm -v "$PWD/ansible/playbooks/files/nginx:/etc/nginx/conf.d:ro" nginx:1.27-alpine nginx -t
```
