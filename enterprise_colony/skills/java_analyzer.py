"""
Java Code Analyzer - Advanced static analysis for Java/Spring Boot
"""

import re
from typing import Any, Dict, List, Tuple


class JavaAnalyzer:
    """Advanced Java code analysis"""

    def __init__(self):
        self.patterns = self._compile_patterns()

    def _compile_patterns(self) -> Dict[str, re.Pattern]:
        """Compile regex patterns for Java analysis"""
        return {
            "class": re.compile(r"(public|private|protected)?\s*class\s+(\w+)"),
            "method": re.compile(r"(public|private|protected)\s+\w+\s+(\w+)\s*\(([^)]*)\)"),
            "field": re.compile(r"private\s+(\w+)\s+(\w+)\s*;"),
            "annotation": re.compile(r"@(\w+)"),
            "import": re.compile(r"import\s+([\w.]+);"),
            "logger": re.compile(r"(Logger|log)\s+\w+\s*="),
            "exception": re.compile(r"throws\s+([\w,\s]+)"),
        }

    def analyze_structure(self, code: str) -> Dict[str, Any]:
        """Analyze Java code structure"""
        return {
            "classes": self._find_classes(code),
            "methods": self._count_methods(code),
            "fields": self._count_fields(code),
            "imports": self._extract_imports(code),
            "annotations": self._extract_annotations(code),
            "has_logger": bool(self.patterns["logger"].search(code)),
            "complexity": self._estimate_complexity(code)
        }

    def _find_classes(self, code: str) -> List[str]:
        """Find all class definitions"""
        return [match.group(2) for match in self.patterns["class"].finditer(code)]

    def _count_methods(self, code: str) -> int:
        """Count method definitions"""
        return len(self.patterns["method"].findall(code))

    def _count_fields(self, code: str) -> int:
        """Count field definitions"""
        return len(self.patterns["field"].findall(code))

    def _extract_imports(self, code: str) -> List[str]:
        """Extract import statements"""
        return [match.group(1) for match in self.patterns["import"].finditer(code)]

    def _extract_annotations(self, code: str) -> List[str]:
        """Extract annotations"""
        return list(set(match.group(1) for match in self.patterns["annotation"].finditer(code)))

    def _estimate_complexity(self, code: str) -> int:
        """Estimate cyclomatic complexity"""
        complexity = 1
        keywords = ["if", "else", "for", "while", "case", "catch", "&&", "||"]
        for keyword in keywords:
            complexity += code.count(keyword)
        return complexity

    def check_spring_patterns(self, code: str) -> Dict[str, bool]:
        """Check Spring Boot patterns"""
        return {
            "uses_controller": "@Controller" in code or "@RestController" in code,
            "uses_service": "@Service" in code,
            "uses_repository": "@Repository" in code,
            "uses_component": "@Component" in code,
            "uses_autowired": "@Autowired" in code,
            "uses_transactional": "@Transactional" in code,
        }
