from agents.base import BaseAgent
from core.llm.openai_client import ask_llm

class ReasoningAgent(BaseAgent):

    name = "reasoning_agent"

    def execute(self, context):

        results = []

        for finding in context["findings"][:20]:

            prompt = f'''
Analyze this Django technical debt:

{finding}

Output:
1. Risk
2. Performance Impact
3. Security Impact
4. Refactor Suggestion
5. Optimized Code
'''

            try:
                response = ask_llm(prompt)
            except Exception as e:
                response = f"LLM Error: {e}"

            results.append({
                "finding": finding,
                "analysis": response
            })

        context["llm_results"] = results

        print(f"LLM analyzed: {len(results)} findings")
