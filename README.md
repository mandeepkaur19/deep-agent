# AI-Powered Code Optimization and Deployment Agent System

A multi-agent system that autonomously analyzes, optimizes, and deploys codebases for improved performance and reliability.

## Features

- **Planning Tool**: AI-driven decomposition of tasks into sub-tasks.
- **Sub-Agents**: Modular agents for analysis and optimization.
- **File System Integration**: Scans, reads, and analyzes code files with AST parsing.
- **AI-Powered Analysis**: Uses OpenAI GPT-4o for intelligent code review and recommendations.
- **Performance Optimization**: Identifies bottlenecks and suggests improvements with code examples.
- **CLI Interface**: Simple command-line tool for execution.
- **Logging and Caching**: Tracks tokens, caches responses, and logs for monitoring.
- **Dry-Run Mode**: Safe testing without modifying files.

## Setup Steps

1. **Ensure Python is installed**: This project requires Python 3.8 or higher. Download from [python.org](https://www.python.org/) if needed.

2. **Create a virtual environment**:
   - Open a terminal in the project folder (`c:\Users\Tanishq\OneDrive\Desktop\deepagents`).
   - Run: `python -m venv venv`
   - Activate: `venv\Scripts\activate` (on Windows).

3. **Install dependencies**:
   - With venv activated, run: `pip install -r requirements.txt`
   - This installs OpenAI, GitPython, pytest, and other tools.

4. **Configure API keys**:
   - Edit the `.env` file and add your OpenAI API key: Get from [OpenAI](https://platform.openai.com/api-keys).
   - Example:
     ```
     OPENAI_API_KEY=your_actual_openai_key
     ```

## Usage Steps

1. **Run the agent**:
   - With venv activated, run: `python main.py optimize --repo /path/to/your/code --task "Optimize this Python codebase"`

3. **Workflow**:
   - **Planning**: Decomposes the task into sub-tasks.
   - **Analysis**: Scans and analyzes Python files for issues.
   - **Optimization**: Provides performance recommendations and code suggestions.
   - **Output**: Saves a structured JSON report to `report.json`.

4. **Example**:
   ```
   python main.py optimize --repo C:\path\to\your\repo
   ```

## Project Summary

This project is an AI-powered multi-agent system designed for automated code optimization. It leverages OpenAI's GPT-4o model to analyze Python codebases, identify performance bottlenecks, bugs, and inefficiencies, and provide actionable recommendations with code examples. The system consists of specialized agents:

- **Planner**: Decomposes high-level tasks into focused sub-tasks.
- **Analyzer**: Scans code files, performs AST parsing, and generates structured reports on issues and improvements.
- **Optimizer**: Suggests optimized code changes based on analysis.

Key features include parallel processing for speed, LRU caching to reduce API calls, comprehensive logging, and a dry-run mode for safe testing. It's built with asyncio for concurrency, supports configurable limits (e.g., max files, tokens), and outputs readable JSON reports. The system is modular, extensible, and focused on delivering quick, reliable code enhancements without requiring deep expertise from the user.

## Steps to Run the Codebase

1. **Clone or prepare the target repository** (if remote):
   - If the repo is on GitHub or another platform, clone it: `git clone <repository-url> <folder-name>`
   - Example: `git clone https://github.com/user/my-repo.git my-repo`
   - If it's a local folder, ensure it's accessible.

2. **Activate the virtual environment**:
   - Open a terminal in the project folder.
   - Run: `venv\Scripts\activate` (on Windows).

3. **Run the optimization**:
   - Use the CLI: `python main.py optimize --repo /path/to/your/repo`
   - Example: `python main.py optimize --repo my-repo`
   - The system will analyze the repo, generate recommendations, and save a report to `report.json`.

4. **View the results**:
   - Open `report.json` to see structured analysis, recommendations, and optimization suggestions.
   - In dry-run mode (default), no files are modified—review the suggestions first.

5. **Optional: Customize**:
   - Edit `config.json` for settings like model, token limits, or max files.
   - Set `dry_run` to `false` in `config.json` to apply changes directly (use with caution).
   This optimizes a Python codebase for better performance.

## Extending the Project

- Add more sub-agents (e.g., for different languages).
- Integrate AMD ROCm tools directly.
- Add web UI or parallel agent execution.
   ```
   Enter market topic to scout (e.g., 'AI startups in healthcare'): electric vehicles
   Planning search for 'electric vehicles'...
   Searching: electric vehicles latest news
   Searching: electric vehicles customer reviews
   Searching: electric vehicles competitors analysis
   Searching: electric vehicles market trends and forecasts
   Analyzing data with OpenAI...
   ==================================================
   Market Intelligence Report for 'electric vehicles'

   SWOT Analysis:
   - Strengths: Rapid adoption, environmental benefits...
   - Weaknesses: High costs, charging infrastructure...
   - Opportunities: Government incentives, tech advancements...
   - Threats: Competition from traditional vehicles...

   Key Trends: Increasing battery efficiency, autonomous features...

   Recommendations: Invest in R&D, partner with utilities for charging...
   ==================================================
   ```

5. **Re-running for the same topic**: It will say "Using cached report from memory." and output instantly.

## Troubleshooting

- **API errors**: Ensure keys are correct and have quota. Tavily has free tiers; OpenAI may require billing setup.
- **Import errors**: Confirm venv is activated and packages are installed.
- **No results**: Check internet connection; Tavily may block certain queries.
- **Rate limits**: Both APIs have limits; add delays if needed (e.g., time.sleep(1) between searches).

## Extending the Project

- **Persistent Memory**: Save reports to a JSON file for cross-session memory.
- **Visuals**: Use matplotlib or plotly to add charts (e.g., trend graphs).
- **More Tools**: Integrate sentiment analysis or export to PDF.
- **Web UI**: Add Flask/Django for a browser interface.
- **Subagents**: Spawn "sub-scouts" for deeper dives (using threading).

This project showcases advanced AI agent skills, perfect for impressing in interviews or portfolios. Demo it with real topics and share the output!