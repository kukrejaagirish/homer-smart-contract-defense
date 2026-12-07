import argparse
import os
from typing import List, Dict, Any

from .core import (
    ReentrancySentinel,
    FlashloanGuard,
    AccessControlAuditor,
    IntegerOverflowSentinel,
    ScorecardEngine,
)


def audit_contract(filepath: str) -> Dict[str, Any]:
    with open(filepath, "r", encoding="utf-8") as f:
        source = f.read()

    filename = os.path.basename(filepath)
    engines = [
        ReentrancySentinel(),
        FlashloanGuard(),
        AccessControlAuditor(),
        IntegerOverflowSentinel(),
    ]

    findings: List[Dict[str, Any]] = []
    for engine in engines:
        findings.extend(engine.scan(source, filename=filename))

    scorecard = ScorecardEngine().evaluate(findings)
    return {"file": filename, "findings": findings, "scorecard": scorecard}


def print_hud(result: Dict[str, Any]) -> None:
    sc = result["scorecard"]
    print("=" * 74)
    print(f" HOMER v1.0.0 | SMART CONTRACT SECURITY AUDIT: {result['file']}")
    print("=" * 74)
    print(f" Score: {sc['score']}/100  |  Rating: {sc['rating']}  |  Gate: {sc['deployment_gate']}")
    print("-" * 74)
    if not result["findings"]:
        print(" [OK] No critical or high-risk EVM vulnerabilities detected.")
    else:
        for idx, f in enumerate(result["findings"], start=1):
            print(f" [{idx}] [{f['severity']}] {f['swc']} - {f['title']} (line {f['line']})")
            print(f"     Detail: {f['detail']}")
            print(f"     Fix:    {f['remediation']}")
    print("=" * 74)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="homer",
        description="HOMER v1.0.0 - Autonomous Smart Contract Security & EVM Reentrancy Defense Engine",
    )
    parser.add_argument("target", nargs="?", default="contracts/VulnerableBank.sol", help="Solidity file or directory")
    args = parser.parse_args()

    if os.path.isdir(args.target):
        for root, _, files in os.walk(args.target):
            for name in sorted(files):
                if name.endswith(".sol"):
                    print_hud(audit_contract(os.path.join(root, name)))
    else:
        print_hud(audit_contract(args.target))


if __name__ == "__main__":
    main()
