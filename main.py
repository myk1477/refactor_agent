import sys
from agents.coordinator.agent import CoordinatorAgent

if len(sys.argv) < 2:
    print("Usage: python main.py <project_path>")
    exit(1)

CoordinatorAgent(sys.argv[1]).run()
