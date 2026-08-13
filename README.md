# Kubernetes GitOps Helper

A CLI tool that generates Kubernetes manifests from a simple YAML configuration file using Jinja2 templates. Designed for GitOps workflows with ArgoCD, Atlantis, or GitLab CI/CD.

## Features

- Generates `deployment.yaml`, `service.yaml`, and `traefik-ingress.yaml` from a single config file
- Uses Jinja2 templates for easy customization
- Validates required fields in input config
- Modular, testable Python code
- GitOps-friendly output structure

## Installation

```bash
pip install -e .
```

Or install dependencies directly:

```bash
pip install -r requirements.txt
```

## Usage

```bash
k8s-gitops-helper -c app-config.yaml -o output/
```

### Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `-c, --config` | Path to input YAML config file | (required) |
| `-o, --output` | Output directory for generated manifests | `output/` |

### Example Config

```yaml
name: my-app
image: nginx:1.25
port: 8080
domain: my-app.example.com
replicas: 3
```

### Generated Manifests

- `output/deployment.yaml` - Kubernetes Deployment with health checks
- `output/service.yaml` - ClusterIP Service
- `output/traefik-ingress.yaml` - Traefik IngressRoute with TLS

## Testing

```bash
pip install pytest
pytest tests/
```

## GitLab CI/CD Integration

Example `.gitlab-ci.yml`:

```yaml
generate-manifests:
  stage: build
  script:
    - pip install -r requirements.txt
    - python -m k8s_gitops_helper.cli -c app-config.yaml -o manifests/
  artifacts:
    paths:
      - manifests/
```

## Directory Structure

```
k8s-gitops-helper/
├── src/
│   └── k8s_gitops_helper/
│       ├── __init__.py
│       ├── cli.py
│       ├── generator.py
│       └── templates/
│           ├── deployment.yaml.j2
│           ├── service.yaml.j2
│           └── traefik-ingress.yaml.j2
├── tests/
│   └── test_generator.py
├── app-config.yaml
├── requirements.txt
├── setup.py
└── output/
```

## License

MIT
