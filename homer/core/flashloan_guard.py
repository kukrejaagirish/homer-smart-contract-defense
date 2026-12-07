import re
from typing import List, Dict, Any


class FlashloanGuard:
    """Detects spot AMM reserve oracle manipulation and flashloan price-skew vectors."""

    SPOT_PATTERNS = [
        (re.compile(r"\bgetReserves\s*\("), "UniswapV2 Spot getReserves() Price Calculation"),
        (re.compile(r"\bbalanceOf\s*\(\s*address\s*\(\s*this\s*\)\s*\)"), "Spot Token Balance Valuation (balanceOf(this))"),
        (re.compile(r"\bslot0\s*\("), "UniswapV3 Spot slot0() Tick Price Read"),
    ]

    def scan(self, source_code: str, filename: str = "Contract.sol") -> List[Dict[str, Any]]:
        findings: List[Dict[str, Any]] = []
        lines = source_code.splitlines()
        has_twap_or_chainlink = bool(
            re.search(r"(latestRoundData|observe\s*\(|TWAP|AggregatorV3Interface)", source_code)
        )

        for idx, raw_line in enumerate(lines, start=1):
            line = raw_line.strip()
            if not line or line.startswith("//"):
                continue

            for pattern, title in self.SPOT_PATTERNS:
                if pattern.search(line):
                    severity = "HIGH" if not has_twap_or_chainlink else "MEDIUM"
                    findings.append({
                        "engine": "FlashloanGuard",
                        "swc": "DEFI-ORACLE-01",
                        "severity": severity,
                        "file": filename,
                        "line": idx,
                        "title": title,
                        "detail": (
                            f"Spot AMM reserve/price primitive `{line}` at line {idx} is manipulable "
                            "within a single atomic flashloan transaction."
                        ),
                        "remediation": "Replace spot reserve reads with Chainlink AggregatorV3 or UniswapV3 TWAP (`observe()`).",
                    })
        return findings
