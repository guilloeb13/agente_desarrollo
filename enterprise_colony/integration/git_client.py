"""
Git Client - Git operations wrapper
"""

import subprocess
from typing import List, Optional, Dict, Any
from pathlib import Path


class GitClient:
    """Git operations client"""

    def __init__(self, repo_path: str = "."):
        self.repo_path = Path(repo_path)

    def status(self) -> Dict[str, Any]:
        """Get git status"""
        result = self._run_command(["git", "status", "--porcelain"])
        return {
            "clean": len(result.strip()) == 0,
            "output": result
        }

    def diff(self, file_path: Optional[str] = None) -> str:
        """Get git diff"""
        cmd = ["git", "diff"]
        if file_path:
            cmd.append(file_path)
        return self._run_command(cmd)

    def add(self, files: List[str]):
        """Stage files"""
        self._run_command(["git", "add"] + files)

    def commit(self, message: str):
        """Create commit"""
        self._run_command(["git", "commit", "-m", message])

    def push(self, branch: str, remote: str = "origin"):
        """Push to remote"""
        self._run_command(["git", "push", remote, branch])

    def create_branch(self, branch_name: str):
        """Create new branch"""
        self._run_command(["git", "checkout", "-b", branch_name])

    def _run_command(self, cmd: List[str]) -> str:
        """Run git command"""
        result = subprocess.run(
            cmd,
            cwd=self.repo_path,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
