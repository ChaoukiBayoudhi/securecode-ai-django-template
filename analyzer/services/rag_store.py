import json
from pathlib import Path
from typing import Dict, List


class SecurityRAGStore:
    """TODO(student): Connect to Qdrant vector search with OWASP/CWE/NIST embeddings."""

    def __init__(self) -> None:
        seed = Path(__file__).resolve().parents[2] / "rag_corpus" / "owasp_cwe_nist_seed.json"
        with open(seed, "r", encoding="utf-8") as f:
            self._docs = json.load(f)

    def retrieve(self, cwe_id: str, top_k: int = 2) -> List[Dict]:
        matched = [d for d in self._docs if d["cwe_id"] == cwe_id]
        return (matched or self._docs)[:top_k]
