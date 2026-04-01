from agents.base_agent import BaseAgent
from tools.file_utils import read_file, write_file
import asyncio

class OptimizerAgent(BaseAgent):
    def __init__(self):
        system_prompt = "You are an optimization expert. Suggest and apply code changes to optimize performance, e.g., using vectorization or parallel processing."
        super().__init__("Optimizer", system_prompt)

    async def execute(self, task):
        """Optimize code based on analysis."""
        repo_path = task.get("repo_path")
        analysis = task.get("analysis", {})
        optimizations = {}

        for file, issues in analysis.items():
            if isinstance(issues, str) and "error" in issues.lower():
                continue
            content = read_file(file)
            # If issues is dict, format it
            if isinstance(issues, dict):
                issues_str = "\n".join(f"{k}: {v}" for k, v in issues.items())
            else:
                issues_str = issues
            prompt = f"Based on this analysis: {issues_str}\nSuggest optimized code:\n{content[:2000]}"
            optimized_code = self.call_openai(prompt)
            if self.config["dry_run"]:
                optimizations[file] = "Dry run: would apply " + optimized_code[:100]
            else:
                write_file(file, optimized_code)
                optimizations[file] = "Optimized"

        return {"optimizations": optimizations}