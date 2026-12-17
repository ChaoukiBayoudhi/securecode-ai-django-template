from typing import Dict, List

try:
    import numpy as np
    from sklearn.ensemble import RandomForestClassifier
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

SEVERITY_MAP = {"LOW": 0.25, "MEDIUM": 0.5, "HIGH": 0.8, "CRITICAL": 1.0}
HIGH_RISK_CWES = {"CWE-78", "CWE-89", "CWE-95", "CWE-502", "CWE-22"}


class MLVulnerabilityPrioritizer:
    """TODO(student): Train on a labeled CVE/CWE dataset and report Precision, Recall, F1."""

    def __init__(self) -> None:
        self.model = None
        if HAS_SKLEARN:
            self.model = RandomForestClassifier(n_estimators=25, random_state=42)
            X = np.array([[1.0, 1.0, 1.0], [0.8, 1.0, 1.0], [0.5, 0.0, 0.0], [0.25, 0.0, 0.0]])
            y = np.array([1, 1, 0, 0])
            self.model.fit(X, y)

    def prioritize(self, findings: List[Dict]) -> List[Dict]:
        scored = []
        for f in findings:
            sev = SEVERITY_MAP.get(f.get("severity", "HIGH"), 0.5)
            high_cwe = 1.0 if f.get("cwe_id") in HIGH_RISK_CWES else 0.0
            reach = 1.0 if f.get("taint_reachable", True) else 0.0
            if HAS_SKLEARN and self.model is not None:
                prob = float(self.model.predict_proba(np.array([[sev, high_cwe, reach]]))[0][1])
            else:
                prob = min(0.99, 0.4 * sev + 0.35 * high_cwe + 0.25 * reach)
            scored.append({
                "finding_id": f["finding_id"],
                "true_positive_prob": round(prob, 4),
                "priority_score": round(0.6 * prob + 0.4 * sev, 4),
            })
        scored.sort(key=lambda x: x["priority_score"], reverse=True)
        return scored
