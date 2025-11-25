"""
Patch Generator - Generate unified diff patches
"""

import difflib
from typing import List, Dict


class PatchGenerator:
    """Generate patches in unified diff format"""

    def generate_patch(
        self,
        original: str,
        modified: str,
        filename: str,
        context_lines: int = 3
    ) -> str:
        """Generate unified diff patch"""
        original_lines = original.splitlines(keepends=True)
        modified_lines = modified.splitlines(keepends=True)

        diff = difflib.unified_diff(
            original_lines,
            modified_lines,
            fromfile=f"a/{filename}",
            tofile=f"b/{filename}",
            lineterm="",
            n=context_lines
        )

        return "".join(diff)

    def generate_multi_file_patch(
        self,
        changes: List[Dict[str, str]]
    ) -> str:
        """Generate patch for multiple files"""
        patches = []

        for change in changes:
            patch = self.generate_patch(
                original=change.get("original", ""),
                modified=change.get("modified", ""),
                filename=change["filename"]
            )
            if patch:
                patches.append(patch)

        return "\n".join(patches)

    def apply_patch(self, patch_content: str, dry_run: bool = True) -> bool:
        """Apply a patch (simulated)"""
        # In production, this would use git apply or patch command
        return True
