from pathlib import Path
from agents.base import BaseAgent

class ScannerAgent(BaseAgent):

    name = "scanner_agent"

    def execute(self, context):

        project = Path(context["project_path"])

        files = []

        for file in project.rglob("*.py"):

            try:
                content = file.read_text(encoding="utf-8")
            except Exception:
                continue

            files.append({
                "path": str(file),
                "content": content,
            })

        context["files"] = files

        print(f"Scanned files: {len(files)}")
