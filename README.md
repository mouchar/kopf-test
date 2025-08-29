# kopf_test

A Kubernetes operator built with [Kopf](https://kopf.readthedocs.io/) framework to handle `gooddata.com/v1/Example` custom resources.

## Features

This operator provides handlers for:
- **on.startup**: Configures the operator when it starts
- **on.create**: Handles creation of new Example resources
- **on.resume**: Handles operator restart scenarios with existing resources
- **on.update**: Handles updates to existing Example resources  
- **on.delete**: Handles cleanup when Example resources are deleted

## Installation

### Prerequisites

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) package manager
- Access to a Kubernetes cluster
- kubectl configured to connect to your cluster

### Setup

1. Install dependencies:
   ```bash
   uv sync
   ```

2. Install the Custom Resource Definition:
   ```bash
   kubectl apply -f manifests/example-crd.yaml
   ```

3. Run the operator:
   ```bash
   uv run kopf run -n default --standalone --dev --log-format full main.py
   ```

## Usage

### Creating an Example Resource

Apply the example resources:
```bash
kubectl apply -f manifests/example-instance.yaml
kubectl apply -f manifests/example-instance2.yaml
```

### Viewing Example Resources

```bash
# List all examples
kubectl get examples

# Get detailed information
kubectl describe example my-example

# View with custom columns
kubectl get examples -o wide
```

### Example Resource Structure

```yaml
apiVersion: gooddata.com/v1
kind: Example
metadata:
  name: my-example
  namespace: default
spec:
  name: "My First Example"
  description: "This is an example resource"
  replicas: 2
  config:
    enabled: true
    timeout: 60
    environment: development
```

## Development

### Running in Development Mode

```bash
# Install development dependencies
uv sync --dev

# Run with verbose logging
KOPF_LOG_LEVEL=DEBUG uv run kopf run -n default --standalone --dev --log-format full --verbose main.py
```

### Project Structure

```
├── main.py                    # Main operator code
├── manifests/
│   ├── example-crd.yaml       # Custom Resource Definition
│   └── example-instance.yaml  # Example resource instance
│   └── example-instance2.yaml # Example resource instance 2
├── pyproject.toml             # Project configuration
└── README.md                  # This file
```

## Operator Behavior

- **Create**: When a new Example resource is created, the operator logs the event and updates the resource status
- **Resume**: When the operator restarts, it reconciles existing Example resources
- **Update**: When an Example resource is modified, the operator processes the changes
- **Delete**: When an Example resource is deleted, the operator performs cleanup

## Configuration

The operator can be configured through environment variables:

- `KOPF_LOG_LEVEL`: Set logging level (DEBUG, INFO, WARNING, ERROR)
- `KOPF_NAMESPACE`: Limit operator to specific namespace (default: all namespaces)

## Monitoring

The operator provides structured logging and updates resource status fields that can be monitored:

- `status.phase`: Current phase of the resource
- `status.message`: Human-readable status message  
- `status.createdAt`: Creation timestamp
- `status.updatedAt`: Last update timestamp
