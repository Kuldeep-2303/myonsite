# Deployment Guide

## Local Development
- Install dependencies: `pip install -r requirements.txt`
- Run orchestrator: `python meta_agent/main.py --goal "your goal" --name agent_name`

## Docker
- Build image: `docker build -t agent_name:latest .`
- Run container: `docker run -p 8000:8000 -p 8080:8080 agent_name:latest`

## Kubernetes
- Apply manifest: `kubectl apply -f deployment.yaml`
- Check status: `kubectl get pods`
- Access metrics: `kubectl port-forward svc/agent_name-metrics 8000:8000`
