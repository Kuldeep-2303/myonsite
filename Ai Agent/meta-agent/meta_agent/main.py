"""
Main orchestrator for meta-agent platform
- Connects all subsystems: goal analysis, architecture, config, codegen, orchestration, monitoring
"""
import argparse
from meta_agent.goal_analysis import GoalAnalyzer
from meta_agent.architecture import ArchitectureSelector
from meta_agent.configuration import ConfigurationEngine
from meta_agent.codegen import CodeGenerator
from meta_agent.orchestration import Orchestrator
from meta_agent.monitoring import MonitoringManager


def main():
    parser = argparse.ArgumentParser(description='Meta-Agent Platform')
    parser.add_argument('--goal', required=True, help='High-level goal for the agent')
    parser.add_argument('--name', help='Agent name (optional)')
    args = parser.parse_args()

    agent_name = args.name or args.goal.lower().replace(' ', '_')
    print(f"[Meta-Agent] Starting agent creation for: {agent_name}")

    # 1. Goal Analysis
    analyzer = GoalAnalyzer()
    goal_analysis = analyzer.analyze(args.goal)
    print(f"[Goal Analysis] Parsed requirements: {goal_analysis['parsed_requirements']}")

    # 2. Architecture Selection
    selector = ArchitectureSelector()
    architecture = selector.select(goal_analysis['parsed_requirements'])
    print(f"[Architecture] Selected architecture: {architecture['agent_type']}")

    # 3. Dynamic Configuration
    config_engine = ConfigurationEngine()
    agent_config = config_engine.configure(architecture)
    print(f"[Configuration] Final agent config: {agent_config}")

    # 4. Code Generation
    codegen = CodeGenerator()
    codegen_output = codegen.generate(agent_config)
    print(f"[CodeGen] Generated files: {codegen_output}")

    # 5. Orchestration (Deployment)
    orchestrator = Orchestrator()
    deployment = orchestrator.deploy(codegen_output)
    print(f"[Orchestration] Deployment status: {deployment['deployment_status']}")

    # 6. Monitoring Setup
    monitoring = MonitoringManager()
    monitoring_setup = monitoring.setup(agent_name)
    print(f"[Monitoring] Dashboard: {monitoring_setup['dashboard_url']}")

    print(f"[Meta-Agent] Agent creation complete for: {agent_name}")

if __name__ == '__main__':
    main()
