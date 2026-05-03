from agents.scanner.agent import ScannerAgent
from agents.ast.agent import ASTAgent
from agents.reasoning.agent import ReasoningAgent
from agents.refactor.agent import RefactorAgent
from agents.patch.agent import PatchAgent
from agents.report.agent import ReportAgent

class CoordinatorAgent:

    def __init__(self, project_path):

        self.context = {
            "project_path": project_path,
            "files": [],
            "findings": [],
            "llm_results": [],
            "patches": [],
        }

        self.pipeline = [
            ScannerAgent(),
            ASTAgent(),
            ReasoningAgent(),
            RefactorAgent(),
            PatchAgent(),
            ReportAgent(),
        ]

    def run(self):

        for agent in self.pipeline:
            print(f"[Agent] Running: {agent.name}")
            agent.execute(self.context)

        print("\nAI Refactor Pipeline Finished")
