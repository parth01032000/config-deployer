# Multi-Environment Config Deployer

A Python-based configuration management and deployment pipeline that validates, provisions, and deploys application config across multiple environments (dev, staging, prod) — built to demonstrate a complete Infrastructure-as-Code and CI/CD workflow using entirely free infrastructure.

## What this project does

Managing configuration consistently across environments is a real problem every platform team deals with — different log levels, connection limits, and feature flags per environment, with the risk of drift or misconfiguration if it's done manually. This project automates that end-to-end:

1. **Python validator** checks each environment's configuration file for required fields and valid values before anything gets deployed.
2. **Terraform** (using the Kubernetes provider) applies validated configuration as Kubernetes ConfigMaps and manages the application Deployment declaratively.
3. **Docker** containerizes a small health-check and metrics service that reads its environment configuration at runtime.
4. **GitHub Actions** orchestrates the full pipeline automatically on every push — spinning up a fresh, disposable Kubernetes cluster inside the CI runner itself, building the image, running Terraform, and verifying the deployment becomes healthy.
5. **Prometheus** integration exposes metrics from the running service for observability.

## Why Terraform targets Kubernetes directly, not a cloud provider

Instead of provisioning cloud infrastructure (which requires billing and account setup), this project points Terraform's `kubernetes` provider directly at the cluster to manage namespaces, ConfigMaps, and Deployments declaratively. This is a legitimate, real-world Terraform pattern for managing in-cluster resources — not a simplification. It also means the entire pipeline is fully reproducible by anyone, with zero cloud cost and no billing setup required.

## Architecture

configs/
dev/app-config.yaml
staging/app-config.yaml
prod/app-config.yaml
app/
config_validator.py → validates config structure and values
server.py → health check (port 8080) + Prometheus metrics (port 8000)
Dockerfile
terraform/
main.tf → Kubernetes namespace, ConfigMap, and Deployment
.github/workflows/
ci-cd.yml → full pipeline: validate → build → provision → deploy → verify


## Pipeline flow

Push to main
│
▼
Validate all environment configs (Python)
│
▼
Build Docker image
│
▼
Spin up ephemeral Kubernetes cluster (kind, inside the CI runner)
│
▼
Load image into cluster
│
▼
Terraform init + apply (provisions namespace, ConfigMap, Deployment)
│
▼
Verify deployment becomes healthy


## Running it locally

Requires: Docker, `kind`, `kubectl`, Terraform, Python 3.11+.

```bash
# Create a local cluster
kind create cluster --name config-deployer-prep

# Validate configs
pip install pyyaml
python3 app/config_validator.py configs/dev/app-config.yaml

# Build and load the image
docker build -t config-deployer:latest ./app
kind load docker-image config-deployer:latest --name config-deployer-prep

# Provision and deploy with Terraform
cd terraform
terraform init
terraform apply
cd ..

# Verify
kubectl get pods -n config-deployer-dev
kubectl get configmap -n config-deployer-dev app-config -o yaml
```

## Tech stack

Python · Terraform (Kubernetes provider) · Docker · Kubernetes (`kind`) · GitHub Actions · Prometheus · YAML-based configuration management

## What I'd add for a production version

- Real cloud deployment (AWS/Azure) behind the same Terraform structure, swapping the provider
- Grafana dashboards on top of the exposed Prometheus metrics
- Secrets management for anything beyond plain config (e.g. HashiCorp Vault or a cloud secrets manager)
- Approval gates before promoting config changes from staging to prod




Claude is AI and can make mistakes. Please double-check responses.
