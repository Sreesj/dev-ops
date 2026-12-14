# DevOps Lab

A tiny Flask app used to learn CI/CD. The app is not the point; the pipeline is.

## Files
| File | Role |
|---|---|
| `app/main.py` | The app (3 endpoints) |
| `tests/test_app.py` | Automated tests, the safety net |
| `requirements*.txt` | Runtime vs. dev-only dependencies |
| `Dockerfile` | Recipe to package the app |
| `.github/workflows/ci.yml` | The CI pipeline |

## Run locally
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements-dev.txt
    ruff check .      # lint
    pytest -v         # test
    python -m app.main   # run on :8000

## With Docker
    docker build -t devops-lab .
    docker run -p 8000:8000 devops-lab
    curl localhost:8000/health

## Exercises
1. **Break it on purpose.** Change `add` to return `a - b`, push a branch, open a PR, watch CI fail, fix it.
2. **Add a lint failure.** Add `import os` (unused) and see `ruff` block the PR.
3. **Add an endpoint + test** (e.g. `/multiply/<a>/<b>`). Tests first, then code.
4. **Protect main.** Settings -> Branches -> require the `test` check before merge.
5. **Publish the image.** Push the image to ghcr.io on merges to main (needs `permissions: packages: write`).
6. **Add a deploy job** that `needs: docker` and only runs on `main`.
