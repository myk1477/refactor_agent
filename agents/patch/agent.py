from pathlib import Path
from agents.base import BaseAgent

class PatchAgent(BaseAgent):

    name = "patch_agent"

    def execute(self, context):

        patch_dir = Path("patches")
        patch_dir.mkdir(exist_ok=True)

        for idx, patch in enumerate(context["patches"], start=1):

            path = patch_dir / f"patch_{idx}.diff"

            path.write_text(
                patch["diff"],
                encoding="utf-8"
            )

        print(f"Patch files: {len(context['patches'])}")
