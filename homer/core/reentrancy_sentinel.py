import re
from typing import List, Dict, Any


class ReentrancySentinel:
    """Detects SWC-107 Reentrancy and Checks-Effects-Interactions (CEI) violations."""

    EXTERNAL_CALL_RE = re.compile(r"\.(call\s*\{?[^;]*|send|transfer)\s*\(")
    STATE_WRITE_RE = re.compile(r"\b([a-zA-Z_][a-zA-Z0-9_]*\s*(?:\[[^\]]+\])?\s*(?:=|\+=|-=|\*=|/=))")
    FUNC_RE = re.compile(r"function\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\([^)]*\)[^{]*\{")

    def scan(self, source_code: str, filename: str = "Contract.sol") -> List[Dict[str, Any]]:
        findings: List[Dict[str, Any]] = []
        lines = source_code.splitlines()

        in_func = False
        func_name = ""
        brace_depth = 0
        has_nonreentrant = False
        external_call_line = None

        for idx, raw_line in enumerate(lines, start=1):
            line = raw_line.strip()
            if not line or line.startswith("//"):
                continue

            if not in_func:
                m = self.FUNC_RE.search(line)
                if m:
                    in_func = True
                    func_name = m.group(1)
                    has_nonreentrant = "nonReentrant" in line
                    brace_depth = line.count("{") - line.count("}")
                    external_call_line = None
                    if brace_depth <= 0:
                        in_func = False
                continue

            brace_depth += line.count("{") - line.count("}")

            if "nonReentrant" in line:
                has_nonreentrant = True

            if self.EXTERNAL_CALL_RE.search(line) and external_call_line is None:
                external_call_line = idx

            elif external_call_line is not None and not has_nonreentrant:
                if self.STATE_WRITE_RE.search(line) and not line.startswith(("uint", "int", "bool", "address", "bytes", "string", "(bool")):
                    findings.append({
                        "engine": "ReentrancySentinel",
                        "swc": "SWC-107",
                        "severity": "CRITICAL",
                        "file": filename,
                        "function": func_name,
                        "line": idx,
                        "external_call_line": external_call_line,
                        "title": f"CEI Violation & Reentrancy Risk in `{func_name}()`",
                        "detail": (
                            f"External call at line {external_call_line} precedes state mutation at line {idx} "
                            f"without a `nonReentrant` guard."
                        ),
                        "remediation": "Apply Checks-Effects-Interactions pattern and add OpenZeppelin `nonReentrant` modifier.",
                    })
                    external_call_line = None

            if brace_depth <= 0:
                in_func = False
                external_call_line = None

        return findings
