from pathlib import Path
from django.test import TestCase
from analyzer.services.ast_sast import run_sast_ast
from analyzer.services.ml_prioritizer import MLVulnerabilityPrioritizer
from analyzer.services.rag_store import SecurityRAGStore
from analyzer.services.sandbox_runner import IsolatedSandboxRunner
from analyzer.services.security_utils import sanitize_submission_path


class SecureCodeDjangoTests(TestCase):
    def test_path_traversal_blocked(self):
        with self.assertRaises(ValueError):
            sanitize_submission_path(Path("/tmp/sc"), "../../etc/passwd.txt")

    def test_python_ast_and_ml(self):
        code = "import os\nos.system('id')\n"
        findings = run_sast_ast("python", code)
        self.assertEqual(findings[0]["cwe_id"], "CWE-78")
        scores = MLVulnerabilityPrioritizer().prioritize(findings)
        self.assertEqual(len(scores), 1)

    def test_rag_and_sandbox_flags(self):
        cites = SecurityRAGStore().retrieve("CWE-89")
        self.assertEqual(cites[0]["cwe_id"], "CWE-89")
        cmd = IsolatedSandboxRunner().build_docker_command("python:3.15-slim", "/tmp", ["pytest"])
        self.assertIn("--network=none", cmd)
