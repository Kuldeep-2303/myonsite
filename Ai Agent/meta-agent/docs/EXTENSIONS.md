# Tool & Plugin Development Guide

## Adding New Tools
- Create a new template in `templates/tools/`
- Register tool in configuration engine
- Update codegen to support new tool integration

## Adding New Memory Systems
- Implement memory system class in `meta_agent/memory/`
- Add template for config and code
- Update architecture selector for new memory type

## Adding New Orchestration Backends
- Implement backend in `meta_agent/orchestration/`
- Add Docker/Podman/containerd templates
- Update orchestrator logic
