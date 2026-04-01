import os
import ast
from pathlib import Path
import json

def scan_directory(repo_path):
    """Scan a directory for Python files."""
    python_files = []
    for root, dirs, files in os.walk(repo_path):
        for file in files:
            if file.endswith('.py'):
                python_files.append(os.path.join(root, file))
    return python_files

def read_file(file_path):
    """Read the contents of a file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def write_file(file_path, content):
    """Write content to a file."""
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

def parse_python_ast(file_path):
    """Parse Python file into AST for analysis."""
    content = read_file(file_path)
    try:
        tree = ast.parse(content)
        return tree
    except SyntaxError as e:
        return f"Syntax error in {file_path}: {e}"

def save_report(report, output_path="report.json"):
    """Save a report as JSON."""
    with open(output_path, 'w') as f:
        json.dump(report, f, indent=4)