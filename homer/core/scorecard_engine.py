from typing import List, Dict, Any


class ScorecardEngine:
    """Computes institutional Web3 security score, rating, and remediation summary."""

    PENALTIES = {
        "CRITICAL": 25,
        "HIGH": 15,
        "MEDIUM": 7,
        "LOW": 3,
    }

    def evaluate(self, findings: List[Dict[str, Any]]) -> Dict[str, Any]:
        counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
        penalty = 0
        for f in findings:
            sev = f.get("severity", "LOW").upper()
            counts[sev] = counts.get(sev, 0) + 1
            penalty += self.PENALTIES.get(sev, 3)

        score = max(0, 100 - penalty)

        if score >= 90:
            rating = "AAA (INSTITUTIONAL GRADE)"
        elif score >= 80:
            rating = "AA (LOW RISK)"
        elif score >= 70:
            rating = "BBB (MODERATE RISK)"
        elif score >= 50:
            rating = "BB (ELEVATED RISK)"
        elif score >= 30:
            rating = "CCC (HIGH RISK)"
        else:
            rating = "D (CRITICAL — DEPLOYMENT BLOCKED)"

        return {
            "score": score,
            "rating": rating,
            "total_findings": len(findings),
            "severity_counts": counts,
            "deployment_gate": "PASS" if counts["CRITICAL"] == 0 and score >= 75 else "BLOCKED",
        }
