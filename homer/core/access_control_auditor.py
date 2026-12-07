import re
from typing import List, Dict, Any


class AccessControlAuditor:
    """Detects tx.origin auth (SWC-115), unprotected proxy initialize(), and selfdestruct (SWC-106)."""

    TX_ORIGIN_RE = re.compile(r"\btx\.origin\b")
    SELFDESTRUCT_RE = re.compile(r"\b(selfdestruct|suicide)\s*\(")
    INIT_FUNC_RE = re.compile(r"function\s+initialize\s*\([^)]*\)\s*(external|public)[^{]*\{")

    def scan(self, source_code: str, filename: str = "Contract.sol") -> List[Dict[str, Any]]:
        findings: List[Dict[str, Any]] = []
        lines = source_code.splitlines()

        for idx, raw_line in enumerate(lines, start=1):
            line = raw_line.strip()
            if not line or line.startswith("//"):
                continue

            if self.TX_ORIGIN_RE.search(line):
                findings.append({
                    "engine": "AccessControlAuditor",
                    "swc": "SWC-115",
                    "severity": "HIGH",
                    "file": filename,
                    "line": idx,
                    "title": "Authorization via `tx.origin` (Phishing Vector)",
                    "detail": f"`tx.origin` used at line {idx}; malicious intermediary contracts can hijack caller identity.",
                    "remediation": "Replace `tx.origin` with `msg.sender` and role-based access control.",
                })

            if self.SELFDESTRUCT_RE.search(line):
                findings.append({
                    "engine": "AccessControlAuditor",
                    "swc": "SWC-106",
                    "severity": "CRITICAL",
                    "file": filename,
                    "line": idx,
                    "title": "Unprotected `selfdestruct` Primitive",
                    "detail": f"`selfdestruct` detected at line {idx}; permanent contract destruction / Ether drain risk.",
                    "remediation": "Remove `selfdestruct` (deprecated in EIP-6780) or gate behind timelocked multisig governance.",
                })

            m = self.INIT_FUNC_RE.search(line)
            if m and "initializer" not in line and "onlyOwner" not in line:
                findings.append({
                    "engine": "AccessControlAuditor",
                    "swc": "SWC-105",
                    "severity": "CRITICAL",
                    "file": filename,
                    "line": idx,
                    "title": "Unprotected Proxy `initialize()` Function",
                    "detail": f"Public/external `initialize()` at line {idx} lacks `initializer` modifier; anyone can claim ownership.",
                    "remediation": "Add OpenZeppelin `initializer` modifier and call `_disableInitializers()` in constructor.",
                })

        return findings
