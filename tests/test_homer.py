import unittest
from homer.core import (
    ReentrancySentinel,
    FlashloanGuard,
    AccessControlAuditor,
    IntegerOverflowSentinel,
    ScorecardEngine,
)
from homer.cli import audit_contract


class TestHomerEngines(unittest.TestCase):
    def test_reentrancy_cei_detection(self):
        sol = """
        function withdraw(uint256 amount) external {
            (bool ok, ) = msg.sender.call{value: amount}("");
            require(ok);
            balances[msg.sender] -= amount;
        }
        """
        findings = ReentrancySentinel().scan(sol, "Bank.sol")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["swc"], "SWC-107")
        self.assertEqual(findings[0]["severity"], "CRITICAL")

    def test_reentrancy_safe_with_nonreentrant(self):
        sol = """
        function withdraw(uint256 amount) external nonReentrant {
            (bool ok, ) = msg.sender.call{value: amount}("");
            require(ok);
            balances[msg.sender] -= amount;
        }
        """
        findings = ReentrancySentinel().scan(sol, "SafeBank.sol")
        self.assertEqual(len(findings), 0)

    def test_flashloan_spot_oracle_detection(self):
        sol = """
        function price() external view returns (uint256) {
            (uint112 r0, uint112 r1, ) = pair.getReserves();
            return (uint256(r1) * 1e18) / uint256(r0);
        }
        """
        findings = FlashloanGuard().scan(sol, "Pool.sol")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["swc"], "DEFI-ORACLE-01")
        self.assertEqual(findings[0]["severity"], "HIGH")

    def test_access_control_tx_origin_and_init(self):
        sol = """
        function initialize(address _gov) external {
            require(tx.origin == _gov);
        }
        """
        findings = AccessControlAuditor().scan(sol, "Proxy.sol")
        swcs = {f["swc"] for f in findings}
        self.assertIn("SWC-115", swcs)
        self.assertIn("SWC-105", swcs)

    def test_integer_overflow_and_erc4626_inflation(self):
        findings = IntegerOverflowSentinel().scan(
            open("contracts/VaultERC4626.sol", "r", encoding="utf-8").read(),
            "VaultERC4626.sol",
        )
        swcs = {f["swc"] for f in findings}
        self.assertIn("SWC-101", swcs)
        self.assertIn("ERC4626-INFLATION", swcs)

    def test_scorecard_and_cli_audit(self):
        res = audit_contract("contracts/VulnerableBank.sol")
        self.assertLess(res["scorecard"]["score"], 75)
        self.assertEqual(res["scorecard"]["deployment_gate"], "BLOCKED")
        clean = ScorecardEngine().evaluate([])
        self.assertEqual(clean["score"], 100)
        self.assertEqual(clean["deployment_gate"], "PASS")


if __name__ == "__main__":
    unittest.main()
