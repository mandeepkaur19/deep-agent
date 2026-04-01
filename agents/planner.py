import json
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

class Planner:
    def __init__(self, config_path="config.json"):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def decompose_task(self, task_description):
        """Use LLM to decompose a high-level task into sub-tasks."""
        prompt = f"""
        You are a task planner for code optimization.
        Decompose the following task into 3-4 specific, actionable sub-tasks focused on analysis and optimization.
        Avoid tasks related to testing or deployment.
        Task: {task_description}
        Output ONLY a JSON array of strings, like: ["Analyze code", "Identify bottlenecks", "Suggest optimizations"].
        Do not include any other text.
        """
        response = self.client.chat.completions.create(
            model=self.config["openai_model"],
            messages=[{"role": "user", "content": prompt}],
            max_tokens=self.config["max_tokens_per_call"]
        )
        content = response.choices[0].message.content.strip()
        print(f"Planner response: {content}")  # Debug
        # Remove markdown code blocks if present
        if content.startswith('```json'):
            content = content[7:]
        if content.endswith('```'):
            content = content[:-3]
        content = content.strip()
        try:
            sub_tasks = json.loads(content)
        except json.JSONDecodeError:
            # Fallback: split by commas
            sub_tasks = [item.strip().strip('"').strip("'") for item in content.split(',') if item.strip()]
        print(f"Tokens used in planning: {response.usage.total_tokens}")
        return sub_tasks