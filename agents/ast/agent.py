import ast
from agents.base import BaseAgent

class ASTAgent(BaseAgent):

    name = "ast_agent"

    def execute(self, context):

        findings = []

        for file in context["files"]:

            try:
                tree = ast.parse(file["content"])
            except Exception:
                continue

            for node in ast.walk(tree):

                if isinstance(node, ast.For):

                    findings.append({
                        "type": "loop_detected",
                        "severity": "medium",
                        "file": file["path"],
                        "line": getattr(node, "lineno", 0),
                        "message": "Loop detected"
                    })

                if isinstance(node, ast.Call):

                    attr = getattr(node.func, "attr", "")

                    if attr == "get":

                        findings.append({
                            "type": "orm_query",
                            "severity": "high",
                            "file": file["path"],
                            "line": getattr(node, "lineno", 0),
                            "message": "Potential ORM query"
                        })

        context["findings"] = findings

        print(f"AST findings: {len(findings)}")
