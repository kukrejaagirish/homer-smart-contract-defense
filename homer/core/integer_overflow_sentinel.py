import re
from typing import List, Dict, Any


class IntegerOverflowSentinel:
    """Audits unchecked arithmetic blocks and ERC-4626 first-depositor share inflation risks."""

    UNCHECKED_RE = re.compile(r"\bunchecked\s*\{")
    ERC4626_HINT_RE = re.compile(r"\b(totalSupply|convertToShares|deposit|mint)\b")

    def scan(self, source_code: str, filename: str = "Contract.sol") -> List[Dict[str, Any]]:
        findings: List[Dict[str, Any]] = []
        lines = source_code.splitlines()

        for idx, raw_line in enumerate(lines, start=1):
            line = raw_line.strip()
            if not line or line.startswith("//"):
                continue

            if self.UNCHECKED_RE.search(line):
                findings.append({
                    "engine": "IntegerOverflowSentinel",
                    "swc": "SWC-101",
                    "severity": "MEDIUM",
                    "file": filename,
                    "line": idx,
                    "title": "Unchecked Arithmetic Block (`unchecked { ... }`)",
                    "detail": f"`unchecked` block at line {idx} bypasses Solidity 0.8+ overflow/underflow checks.",
                    "remediation": "Verify strict loop/bounds invariants or move arithmetic outside `unchecked`.",
                })

        if "totalSupply" in source_code and ("shares" in source_code or "convertToShares" in source_code):
            if "_decimalsOffset" not in source_code and "MINIMUM_LIQUIDITY" not in source_code:
                findings.append({
                    "engine": "IntegerOverflowSentinel",
                    "swc": "ERC4626-INFLATION",
                    "severity": "HIGH",
                    "file": filename,
                    "line": 1,
                    "title": "ERC-4626 First-Depositor Share Inflation Risk",
                    "detail": "Vault share math lacks virtual shares (`_decimalsOffset`) or dead-shares (`MINIMUM_LIQUIDITY`).",
                    "remediation": "Implement OpenZeppelin ERC-4626 `_decimalsOffset()` virtual shares or burn initial minimum liquidity.",
                })

        return findings
