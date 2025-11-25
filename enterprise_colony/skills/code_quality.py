"""
Code Quality Analyzer - Multi-language code quality assessment
"""

from typing import Any, Dict, List


class CodeQuality:
    """Code quality metrics and analysis"""

    def __init__(self):
        self.thresholds = {
            "max_function_length": 50,
            "max_file_length": 500,
            "max_complexity": 10,
            "min_comment_ratio": 0.1
        }

    def analyze(self, code: str, language: str) -> Dict[str, Any]:
        """Analyze code quality"""
        metrics = {
            "lines_of_code": self._count_lines(code),
            "comment_lines": self._count_comments(code, language),
            "blank_lines": self._count_blank_lines(code),
            "code_lines": 0,
            "comment_ratio": 0.0,
            "violations": []
        }

        metrics["code_lines"] = metrics["lines_of_code"] - metrics["comment_lines"] - metrics["blank_lines"]
        if metrics["code_lines"] > 0:
            metrics["comment_ratio"] = metrics["comment_lines"] / metrics["code_lines"]

        metrics["violations"] = self._check_violations(metrics)
        metrics["score"] = self._calculate_quality_score(metrics)

        return metrics

    def _count_lines(self, code: str) -> int:
        """Count total lines"""
        return len(code.splitlines())

    def _count_blank_lines(self, code: str) -> int:
        """Count blank lines"""
        return sum(1 for line in code.splitlines() if not line.strip())

    def _count_comments(self, code: str, language: str) -> int:
        """Count comment lines"""
        count = 0
        in_block_comment = False

        for line in code.splitlines():
            stripped = line.strip()

            if language in ["java", "javascript", "typescript"]:
                if "/*" in stripped:
                    in_block_comment = True
                if in_block_comment:
                    count += 1
                if "*/" in stripped:
                    in_block_comment = False
                elif stripped.startswith("//"):
                    count += 1

            elif language == "python":
                if stripped.startswith("#"):
                    count += 1
                elif '"""' in stripped or "'''" in stripped:
                    count += 1

        return count

    def _check_violations(self, metrics: Dict[str, Any]) -> List[str]:
        """Check for quality violations"""
        violations = []

        if metrics["lines_of_code"] > self.thresholds["max_file_length"]:
            violations.append(f"File too long: {metrics['lines_of_code']} lines")

        if metrics["comment_ratio"] < self.thresholds["min_comment_ratio"]:
            violations.append(f"Low comment ratio: {metrics['comment_ratio']:.2%}")

        return violations

    def _calculate_quality_score(self, metrics: Dict[str, Any]) -> int:
        """Calculate overall quality score (0-100)"""
        score = 100

        # Deduct for violations
        score -= len(metrics["violations"]) * 10

        # Deduct for low comment ratio
        if metrics["comment_ratio"] < self.thresholds["min_comment_ratio"]:
            score -= 20

        return max(0, min(100, score))

    def suggest_improvements(self, metrics: Dict[str, Any]) -> List[str]:
        """Suggest code quality improvements"""
        suggestions = []

        if metrics["comment_ratio"] < 0.1:
            suggestions.append("Add more comments to explain complex logic")

        if metrics["lines_of_code"] > 500:
            suggestions.append("Consider splitting into smaller modules")

        if not metrics["violations"]:
            suggestions.append("Code quality looks good!")

        return suggestions
