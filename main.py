import argparse
import asyncio
import json
import logging
from agents.planner import Planner
from agents.analyzer import AnalyzerAgent
from agents.optimizer import OptimizerAgent
from tools.file_utils import save_report

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(name)s - %(levelname)s - %(message)s')

class Orchestrator:
    def __init__(self):
        self.planner = Planner()
        self.agents = {
            "analyzer": AnalyzerAgent(),
            "optimizer": OptimizerAgent()
        }

    async def run_workflow(self, task_description, repo_path):
        """Run the full agent workflow with parallelism."""
        logger = logging.getLogger("Orchestrator")
        logger.info("Planning task...")
        sub_tasks = self.planner.decompose_task(task_description)
        logger.info(f"Sub-tasks: {sub_tasks}")

        results = {}
        context = {"repo_path": repo_path}

        # Execute analyzer
        analysis_result = await self.agents["analyzer"].execute(context)
        results["analyzer"] = analysis_result
        context.update(analysis_result)

        # Execute optimizer
        result = await self.agents["optimizer"].execute(context)
        results["optimizer"] = result

        # Aggregate and save report
        report = {
            "task": task_description,
            "repo": repo_path,
            "results": results
        }
        save_report(report)
        logger.info("Workflow complete. Report saved to report.json")
        return report

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Code Optimization Agent")
    parser.add_argument("command", choices=["optimize"], help="Command to run")
    parser.add_argument("--repo", required=True, help="Path to the code repository")
    parser.add_argument("--task", default="Optimize this Python codebase", help="Task description")
    args = parser.parse_args()

    orchestrator = Orchestrator()
    asyncio.run(orchestrator.run_workflow(args.task, args.repo))

if __name__ == "__main__":
    main()