import argparse
import os
import shutil
from jinja2 import Environment, FileSystemLoader
import yaml
import subprocess

TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), 'templates', 'agent_template')
GEN_DIR = os.path.join(os.path.dirname(__file__), 'generated_agents')

EXTRA_TEMPLATES = {
    'Dockerfile': os.path.join(os.path.dirname(__file__), 'templates', 'Dockerfile.j2'),
    'k8s_deployment.yaml': os.path.join(os.path.dirname(__file__), 'templates', 'k8s_deployment.yaml.j2'),
}

def render_template(template_path, context):
    env = Environment(loader=FileSystemLoader(os.path.dirname(template_path)))
    template = env.get_template(os.path.basename(template_path))
    return template.render(context)

def generate_agent(goal, agent_name, build_docker=False):
    agent_dir = os.path.join(GEN_DIR, agent_name)
    if os.path.exists(agent_dir):
        shutil.rmtree(agent_dir)
    os.makedirs(agent_dir)

    # Context for templates
    context = {
        'goal': goal,
        'agent_name': agent_name,
        'metrics_port': 8000,
        'health_port': 8080,
    }

    # Render agent_template files
    for fname in ['main.py.j2', 'requirements.txt.j2', 'config.yaml.j2']:
        out_name = fname.replace('.j2', '')
        out_path = os.path.join(agent_dir, out_name)
        tpath = os.path.join(TEMPLATES_DIR, fname)
        with open(out_path, 'w') as f:
            f.write(render_template(tpath, context))

    # Render Dockerfile and k8s manifest
    for out_name, tpath in EXTRA_TEMPLATES.items():
        out_path = os.path.join(agent_dir, out_name if not out_name.endswith('.j2') else out_name[:-3])
        with open(out_path, 'w') as f:
            f.write(render_template(tpath, context))

    print(f"Agent generated at {agent_dir}")

    if build_docker:
        subprocess.run(['docker', 'build', '-t', agent_name.lower() + ':latest', agent_dir], check=True)
        print(f"Docker image built: {agent_name.lower()}:latest")

    # Change directory to the generated agent folder
    os.chdir(agent_dir)
    print(f"Changed directory to {agent_dir}")
    os.system('pip install -r requirements.txt')
    os.system('python main.py')

def main():
    parser = argparse.ArgumentParser(description='Meta-AI Agent Generator')
    parser.add_argument('--goal', required=True, help='High-level goal for the agent')
    parser.add_argument('--name', help='Agent name (optional, defaults to goal-based)')
    parser.add_argument('--build-docker', action='store_true', help='Build Docker image after generation')
    args = parser.parse_args()

    agent_name = args.name or args.goal.lower().replace(' ', '_')
    generate_agent(args.goal, agent_name, build_docker=args.build_docker)

if __name__ == '__main__':
    main()
