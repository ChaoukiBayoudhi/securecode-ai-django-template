import ast
import re
from typing import Dict, List

DANGEROUS_PYTHON_SINKS = {
    "eval": ("CWE-95", "Dynamic code evaluation via eval()"),
    "exec": ("CWE-95", "Dynamic code execution via exec()"),
    "system": ("CWE-78", "OS Command Injection via os.system()"),
    "execute": ("CWE-89", "Potential SQL Injection in cursor.execute()"),
}


def run_sast_ast(language: str, source_code: str) -> List[Dict]:
    findings: List[Dict] = []
    lines = source_code.splitlines()

    if language == "python":
        tree = ast.parse(source_code)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                fn = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "")
                if fn in DANGEROUS_PYTHON_SINKS:
                    cwe, title = DANGEROUS_PYTHON_SINKS[fn]
                    lineno = getattr(node, "lineno", 1)
                    findings.append({
                        "finding_id": f"PY-{len(findings)+1:03d}",
                        "cwe_id": cwe,
                        "title": title,
                        "line_number": lineno,
                        "code_snippet": lines[lineno - 1].strip() if lineno <= len(lines) else "",
                        "severity": "CRITICAL" if cwe in {"CWE-78", "CWE-89"} else "HIGH",
                        "taint_reachable": True,
                    })
        return findings

    # TODO(student): Replace starter patterns with Tree-sitter + Semgrep/SpotBugs/ESLint
    patterns = [
        (r"(Statement|executeQuery|createQuery)\s*\(", "CWE-89", "Potential SQL Injection"),
        (r"(Runtime\.getRuntime\(\)\.exec|eval\(|innerHTML)", "CWE-78", "Dangerous execution or XSS sink"),
    ]
    for idx, line in enumerate(lines, start=1):
        for regex, cwe, title in patterns:
            if re.search(regex, line):
                findings.append({
                    "finding_id": f"{language[:2].upper()}-{len(findings)+1:03d}",
                    "cwe_id": cwe,
                    "title": title,
                    "line_number": idx,
                    "code_snippet": line.strip(),
                    "severity": "HIGH",
                    "taint_reachable": True,
                })
    return findings
