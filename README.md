# xano-rds-api

Minimal FastAPI test project that queries a Xano API (configured via `XANO_BASE_URL` in `config.py`) for an `artists` resource.

Quick start

```bash

python -m venv venv
venv\Scripts\activate    # Windows
pip install -r requirements.txt
uvicorn main: app --reload

```

Example requests

List artists ( temporarily disabled due to upstream timeouts; query individual artists instead ):

```bash
# Query a specific artist by id (IDs may be UUIDs)
curl http://127.0.0.1:8000/artists/955d23dd-0831-4eb7-b689-4b58499b74af
```

Notes:

- This service now exclusively queries Xano ( no local fallback ). If Xano is unreachable, requests will return 502/504 errors.
- Prefer querying specific artists by id to avoid upstream bulk timeouts.


Create artist ( currently local, we will upgrade; only `name` is required ):

```bash
curl -X POST http://127.0.0.1:8000/artists/ -H "Content-Type: application/json" -d '{"name": "New Artist"}'
```

Options for upgrade 

Serverless ( API Gateway + Lambda ): low ops, pay-per-use, use Mangum to run FastAPI or deploy as a container image to Lambda. Good for infrequent traffic and simpler autoscaling.
Containers ( ECS Fargate + ALB ) [ recommended ]: predictable container model, easier local parity ( no cold starts ), service autoscaling, integrated load balancing, health checks.
Fully managed ( App Runner ): simplest if you want “ deploy container with automatic HTTPS ”.
