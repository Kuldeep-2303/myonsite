# Meta-AI Agent

An AI meta-agent that generates runnable AI agent projects from high-level goals, complete with monitoring, containerization, and Kubernetes deployment.

## Features
- CLI meta-agent to generate new agent projects from templates
- Each agent includes:
  - Python worker loop
  - Prometheus metrics endpoint (port 8000)

# Meta-Agent Platform

An advanced meta-agent system for autonomous agent design, configuration, deployment, and lifecycle management at enterprise scale.

## Features
- Goal analysis (NLP/transformer-based)
- Architecture selection (RL/rule-based)
- Dynamic agent configuration (memory, tools, task loop)
- Code generation (Python, multi-language, Jinja2 templates)
- Containerization & orchestration (Docker, Kubernetes, multi-env)
- Monitoring, evolution, and lifecycle management
- Extensible plugin architecture for tools, memory, orchestration

## Quick Start
1. **Clone the repo:**
   ```sh
   git clone <your-repo-url>
   cd meta-agent
   ```
2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Generate a new agent:**
   ```sh
   python -m meta_agent.main --goal "Monitor social media for brand mentions" --name brand_monitor_agent
   ```
   This will create a folder in `generated_agents/brand_monitor_agent` with all necessary files.

4. **Run the generated agent locally:**
   ```sh
   cd generated_agents/brand_monitor_agent
   pip install -r requirements.txt
   python main.py
   ```
   - The agent will start:
     - Prometheus metrics endpoint on [http://localhost:8000](http://localhost:8000)
     - Health endpoint on [http://localhost:8080/health](http://localhost:8080/health)

5. **Build the Docker image:**
   ```sh
   docker build -t brand_monitor_agent:latest .
   ```

6. **Deploy to Kubernetes:**
   ```sh
   kubectl apply -f deployment.yaml
   ```
   - This will create a Deployment and Service for your agent.
   - The Service exposes the Prometheus metrics endpoint on port 8000.
   - Readiness and liveness probes use the /health endpoint on port 8080.

## Documentation
- [API Documentation](docs/API.md)
- [Architecture Guide](docs/ARCHITECTURE.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Tool & Plugin Development](docs/EXTENSIONS.md)

## Security & Compliance
- Sandboxed agent code execution
- Secure secret management
- Audit trails and compliance validation

## CI/CD
- Automated build and test pipeline in `.github/workflows/ci.yml`
  - Prometheus metrics endpoint on [http://localhost:8000](http://localhost:8000)
