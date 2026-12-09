# AWS Network Foundation & Cloud Ops Demo

A portfolio project combining reusable AWS network infrastructure with a small containerized API and a practical CI/Kubernetes delivery example.

> **Learning / portfolio project:** This repository contains infrastructure and application code plus automated checks. It does not claim that the infrastructure or application has been deployed to AWS or a live Kubernetes cluster. Deploy only in an account or cluster where you have explicit permission and understand the costs.

## Project 1: AWS Network Foundation with Terraform

Provisions a two-AZ AWS network foundation with public and private subnets, controlled outbound routing, and VPC Flow Logs.

### Architecture

```text
                         Internet
                            |
                     Internet Gateway
                            |
              +-------------+-------------+
              |                           |
        Public subnet A             Public subnet B
           (AZ A)                      (AZ B)
              |
         NAT Gateway (optional)
              |
       Private route table
              |
        +-----+-----+
        |           |
   Private A    Private B
   (application)(application)

VPC Flow Logs ---> CloudWatch Logs
```

### Resources

- VPC with DNS support and DNS hostnames enabled
- Two public and two private subnets across two Availability Zones
- Internet Gateway and public route table
- Optional NAT Gateway, Elastic IP, and private route table
- CloudWatch Log Group for VPC Flow Logs
- IAM role and policy for Flow Logs delivery

### Terraform quick start

Prerequisites: Terraform >= 1.6, AWS CLI, and sandbox IAM permissions.

```bash
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars for your sandbox.
terraform fmt -recursive
terraform init
terraform validate
terraform plan
```

Review the plan before running `terraform apply`. Set `enable_nat_gateway = false` for a lower-cost validation exercise; private subnets will then have no internet egress through this project.

## Project 2: Containerized Cloud Ops Demo API

A Python Flask service that demonstrates application delivery fundamentals:

- REST endpoints: `/`, `/health`, and `/api/v1/status`
- Unit tests with pytest
- Docker image built from a slim Python base image
- Non-root container user, health check, and Gunicorn runtime
- Kubernetes Deployment with two replicas, readiness/liveness probes, resource requests/limits, and restricted container security context
- Kubernetes ClusterIP Service
- GitHub Actions workflow to install dependencies, run tests, and build the container image

### Run the API locally

```bash
cd app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python main.py
```

Test at http://localhost:8080/health.

### Run tests and build the image

```bash
pytest -v
docker build -t cloud-ops-demo:1.0.0 .
docker run --rm -p 8080:8080 cloud-ops-demo:1.0.0
```

### Kubernetes deployment

Build and push the image to a registry your cluster can access, update the image reference in `k8s/deployment.yaml`, then run:

```bash
kubectl apply -f k8s/
kubectl rollout status deployment/cloud-ops-demo
kubectl get service cloud-ops-demo
```

The application workflow tests the code and builds the image. It does not push to a registry, deploy to Kubernetes, or access AWS credentials.

## Repository structure

```text
.
├── .github/workflows/
│   ├── terraform.yml
│   └── app-ci.yml
├── app/
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   ├── test_main.py
│   └── README.md
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
├── main.tf
├── variables.tf
├── outputs.tf
├── versions.tf
├── terraform.tfvars.example
├── Makefile
└── SECURITY.md
```

## CI checks

- Terraform workflow: formatting, backend-free initialization, validation, and Checkov static scanning.
- Application workflow: Python unit tests and Docker image build.
- Neither workflow applies Terraform, pushes an image, or deploys a workload.

## Cost and production considerations

- NAT Gateway has hourly and data-processing charges; an Elastic IP may also incur charges depending on AWS billing rules.
- CloudWatch Logs ingestion and retention incur charges.
- One NAT Gateway is a cost-saving lab pattern, not a multi-AZ highly available egress design.
- Before production use, review network resilience, IAM permissions, log retention, image scanning, secret management, registry access, ingress/TLS, autoscaling, and observability.

## Cleanup

If you deployed the Terraform stack, inspect the target account and workspace, then review and approve:

```bash
terraform plan -destroy
terraform destroy
```

If you deployed the Kubernetes workload, remove it with:

```bash
kubectl delete -f k8s/
```

Only delete resources created for this lab.

## Validation status

The repository contains Terraform configuration, application tests, container build instructions, Kubernetes manifests, and CI workflows. A successful AWS deployment, live Kubernetes deployment, or production readiness assessment is not claimed. Run the checks in your own authorized environment and document the actual results before presenting them as completed.
