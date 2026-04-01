import subprocess
import sys
import os

def run_command(command, cwd=None, capture_output=True):
    """Run a terminal command and return output."""
    try:
        result = subprocess.run(
            command, shell=True, cwd=cwd, capture_output=capture_output, text=True, timeout=60
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "Command timed out"
    except Exception as e:
        return -1, "", str(e)

def compile_python(file_path):
    """Compile a Python file to check for syntax errors."""
    return run_command(f"python -m py_compile {file_path}")

def run_tests(repo_path):
    """Run pytest in the repo."""
    return run_command("pytest", cwd=repo_path)

def install_dependencies(repo_path):
    """Install dependencies from requirements.txt if exists."""
    req_file = os.path.join(repo_path, "requirements.txt")
    if os.path.exists(req_file):
        return run_command("pip install -r requirements.txt", cwd=repo_path)
    return 0, "No requirements.txt found", ""