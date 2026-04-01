from git import Repo
import os

def init_git_repo(repo_path):
    """Initialize a git repo if not already."""
    if not os.path.exists(os.path.join(repo_path, ".git")):
        Repo.init(repo_path)
        return "Git repo initialized"
    return "Git repo already exists"

def commit_changes(repo_path, message="Auto-commit by agent"):
    """Commit all changes."""
    repo = Repo(repo_path)
    repo.git.add(A=True)
    repo.index.commit(message)
    return "Changes committed"

def create_branch(repo_path, branch_name):
    """Create and checkout a new branch."""
    repo = Repo(repo_path)
    repo.git.checkout('-b', branch_name)
    return f"Branch {branch_name} created and checked out"

def revert_changes(repo_path):
    """Revert uncommitted changes."""
    repo = Repo(repo_path)
    repo.git.reset('--hard')
    return "Changes reverted"