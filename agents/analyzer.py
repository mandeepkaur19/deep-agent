from agents.base_agent import BaseAgent
from tools.file_utils import scan_directory, read_file, parse_python_ast
import asyncio
import re

class AnalyzerAgent(BaseAgent):
    def __init__(self):
        system_prompt = "You are a code analyzer expert. Analyze Python code for performance bottlenecks, bugs, and optimization opportunities. Structure your response with clear headings like ### Performance Bottlenecks, ### Bugs and Corrections, ### Recommendations."
        super().__init__("Analyzer", system_prompt)

    async def execute(self, task):
        """Analyze code in the given repo."""
        repo_path = task.get("repo_path")
        if not repo_path:
            return "No repo path provided"

        python_files = scan_directory(repo_path)
        max_files = self.config.get("max_files", 10)
        python_files = python_files[:max_files]  # Limit to max_files
        analysis = {}
        for file in python_files:
            content = read_file(file)
            ast_tree = parse_python_ast(file)
            if isinstance(ast_tree, str):  # Error
                analysis[file] = ast_tree
                continue

            # Use AI to analyze
            prompt = f"Analyze this Python code for optimization:\n{content[:2000]}"  # Truncate
            ai_analysis = self.call_openai(prompt)
            # Parse the response into structured format
            structured_analysis = self.parse_analysis(ai_analysis)
            analysis[file] = structured_analysis

        return {"analysis": analysis}

    def parse_analysis(self, text):
        """Parse the AI analysis text into a structured dict."""
        sections = re.split(r'##+\s*', text)
        result = {}
        current_key = None
        for section in sections:
            section = section.strip()
            if not section:
                continue
            lines = section.split('\n', 1)
            if len(lines) > 1:
                header = lines[0].strip()
                content = lines[1].strip()
                if 'performance' in header.lower():
                    current_key = 'performance_bottlenecks'
                elif 'bug' in header.lower() or 'correction' in header.lower():
                    current_key = 'bugs_corrections'
                elif 'recommendation' in header.lower():
                    current_key = 'recommendations'
                else:
                    current_key = header.lower().replace(' ', '_')
                result[current_key] = content
            else:
                if current_key:
                    result[current_key] += '\n' + section
        return result