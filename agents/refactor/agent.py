from agents.base import BaseAgent

class RefactorAgent(BaseAgent):

    name = "refactor_agent"

    def execute(self, context):

        patches = []

        for item in context["llm_results"]:

            finding = item["finding"]

            if finding["type"] == "orm_query":

                diff = '''
- User.objects.get(id=user_id)
+ User.objects.select_related("profile").get(id=user_id)
'''

            else:
                diff = "# manual review required"

            patches.append({
                "file": finding["file"],
                "line": finding["line"],
                "diff": diff,
                "analysis": item["analysis"]
            })

        context["patches"] = patches

        print(f"Patches generated: {len(patches)}")
