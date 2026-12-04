# FastAPI Starter

Fork of a minimal, production‑leaning FastAPI template with testing (coverage), linting/formatting, Docker, and CI. Ships with a root endpoint and a health check.

## Features
- FastAPI + Uvicorn
- Pydantic Settings for configuration management
- Custom logging with TRACE level support
- Testing with pytest + pytest-cov (HTML/XML coverage, 85% threshold)
- Ruff for linting and formatting; optional mypy typing
- Dockerfile and GitHub Actions CI (Python 3.13)

## Endpoints
- `GET /` → `{ "message": "Bonjour de Mahdi - version 2" }`
- `GET /health` → `{ "ok": true }`
- `GET /medicine` → example medicine catalogue

## Quick Start
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env  # Optional: customize your environment variables
uvicorn app.main:app --reload --port 8000
```

Open [http://localhost:8000](http://localhost:8000) and [http://localhost:8000/health](http://localhost:8000/health)

## Testing with Coverage

```bash
pytest
# Outputs: htmlcov/ (HTML), coverage.xml (XML), threshold enforced via pyproject.toml
```

## Linting and Formatting

```bash
ruff check .
ruff format .
# Optional typing
mypy app
```

## Docker

```bash
docker build -t fastapi-starter .
docker run -p 8000:8000 fastapi-starter
```

## CI/CD

GitHub Actions validates the Python application, Docker image, Terraform configuration,
and Kubernetes manifests. After a successful CI run, the CD workflow publishes an
immutable image, applies the OpenShift configuration, deploys the API, and verifies its
health. See `.github/workflows/ci.yml` and `.github/workflows/cd.yml`.

Live application: <https://fastapi-route-mehdi7bs-dev.apps.rm3.7wse.p1.openshiftapps.com>

## License

MIT. See [LICENSE](./LICENSE).
