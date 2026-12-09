# Cloud Ops Demo API

A small Python API used to demonstrate a practical DevOps delivery workflow.

## Endpoints

- `GET /` — service information
- `GET /health` — health check for container and Kubernetes probes
- `GET /api/v1/status` — environment and version information

## Run locally

```bash
cd app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python main.py
```

Open http://localhost:8080/health.

## Run tests

```bash
pytest -v
```

## Build and run the container

```bash
docker build -t cloud-ops-demo:1.0.0 .
docker run --rm -p 8080:8080 cloud-ops-demo:1.0.0
```

## Deploy to Kubernetes

Build the image in a registry accessible to your cluster, update the image in `k8s/deployment.yaml`, then run:

```bash
kubectl apply -f k8s/
kubectl rollout status deployment/cloud-ops-demo
kubectl get service cloud-ops-demo
```

The GitHub Actions workflow runs unit tests and validates that the container image can be built. It does not push an image or deploy to AWS automatically.
