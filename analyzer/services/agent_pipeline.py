import difflib
from typing import Dict, List, Tuple
from analyzer.services.rag_store import SecurityRAGStore
from analyzer.services.sandbox_runner import IsolatedSandboxRunner


class MultiAgentRemediationPipeline:
    def __init__(self, max_retries: int = 3) -> None:
        self.max_retries = max_retries
        self.rag = SecurityRAGStore()
        self.sandbox = IsolatedSandboxRunner()

    def run(self, source_code: str, findings: List[Dict]) -> Tuple[List[Dict], List[Dict], str]:
        if not findings:
            return [], [], "CLEAN_NO_FINDINGS"

        top = findings[0]
        citations = self.rag.retrieve(top["cwe_id"])
        validations: List[Dict] = []

        for attempt in range(1, self.max_retries + 1):
            candidate = source_code
            if top["cwe_id"] == "CWE-78" and "os.system(" in candidate:
                candidate = candidate.replace("import os", "import subprocess").replace("os.system(", "subprocess.run([")

            val = self.sandbox.run_validation_suites(candidate, attempt)
            validations.append(val)
            if val["all_passed"]:
                diff = "\n".join(difflib.unified_diff(source_code.splitlines(), candidate.splitlines(), lineterm=""))
                return [{
                    "finding_id": top["finding_id"],
                    "unified_diff": diff,
                    "citations": citations,
                }], validations, "VERIFIED_BY_SANDBOX"

        return [], validations, "UNVERIFIED_MAX_RETRIES"
