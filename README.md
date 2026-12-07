# HOMER v1.0.0 — Autonomous Smart Contract Security & EVM Reentrancy Defense Engine

> **Project #12** in the Enterprise Cybersecurity & Threat Defense Portfolio by **Mr. Girish Ramesh Kukreja (GK)**, Cybersecurity Researcher.

HOMER is a zero-dependency, deterministic Solidity static & symbolic security auditing engine designed for Web3 protocols, DeFi lending pools, ERC-4626 vaults, and CI/CD smart contract deployment gates. It detects **SWC-107 Reentrancy / CEI violations**, **AMM Flashloan Spot-Oracle manipulation**, **Proxy `initialize()` hijacks**, **`tx.origin` phishing**, and **ERC-4626 first-depositor share inflation**.

---

## Core Security Engines

| Engine | Target Threat Class | Standards / Taxonomy |
| :--- | :--- | :--- |
| **`ReentrancySentinel`** | External calls (`.call`, `.send`, `.transfer`) preceding state mutations without `nonReentrant` | `SWC-107`, OWASP SC01 |
| **`FlashloanGuard`** | Spot AMM reserve oracle manipulation (`getReserves()`, `slot0()`, `balanceOf(this)`) | `DEFI-ORACLE-01`, OWASP SC02 |
| **`AccessControlAuditor`** | Unprotected proxy `initialize()`, `tx.origin` auth, and `selfdestruct` primitives | `SWC-105`, `SWC-106`, `SWC-115` |
| **`IntegerOverflowSentinel`** | `unchecked { ... }` arithmetic blocks & ERC-4626 first-depositor share inflation | `SWC-101`, `ERC4626-INFLATION` |
| **`ScorecardEngine`** | Institutional 0–100 security scoring, S&P-style rating, and zero-critical deployment gate | CI/CD Security Gate |

---

## Live Operational Terminal Captures

### 1. HOMER CLI Multi-Contract Audit Overview
<a href="docs/images/01_homer_cli_overview.svg"><img src="docs/images/01_homer_cli_overview.svg" width="900" alt="HOMER CLI Overview" /></a>

### 2. ReentrancySentinel (SWC-107) & AccessControlAuditor
<a href="docs/images/02_reentrancy_cei_sentinel.svg"><img src="docs/images/02_reentrancy_cei_sentinel.svg" width="900" alt="ReentrancySentinel SWC-107 Audit" /></a>

### 3. FlashloanGuard (DEFI-ORACLE-01) & Proxy Initializer Audit
<a href="docs/images/03_flashloan_oracle_guard.svg"><img src="docs/images/03_flashloan_oracle_guard.svg" width="900" alt="FlashloanGuard DeFi Oracle Audit" /></a>

### 4. Unit Test Verification & Executive Audit Scorecard
<a href="docs/images/04_executive_audit_scorecard.svg"><img src="docs/images/04_executive_audit_scorecard.svg" width="900" alt="Executive Audit Scorecard" /></a>

---

## Quick Start

```bash
git clone https://github.com/kukrejaagirish/homer-smart-contract-defense.git
cd homer-smart-contract-defense

# Run full audit across sample Solidity contracts
python3 -m homer.cli contracts/

# Audit a single contract
python3 -m homer.cli contracts/VulnerableBank.sol

# Run unit test suite
PYTHONPATH=. python3 -m unittest discover -s tests -v
```

---

## Repository Structure

```text
homer-smart-contract-defense/
├── homer/
│   ├── __init__.py
│   ├── cli.py
│   └── core/
│       ├── __init__.py
│       ├── reentrancy_sentinel.py
│       ├── flashloan_guard.py
│       ├── access_control_auditor.py
│       ├── integer_overflow_sentinel.py
│       └── scorecard_engine.py
├── contracts/
│   ├── VulnerableBank.sol
│   ├── LendingPool.sol
│   └── VaultERC4626.sol
├── tests/
│   └── test_homer.py
├── docs/images/
│   ├── 01_homer_cli_overview.svg
│   ├── 02_reentrancy_cei_sentinel.svg
│   ├── 03_flashloan_oracle_guard.svg
│   └── 04_executive_audit_scorecard.svg
├── generate_screenshots.py
├── setup.py
├── pyproject.toml
├── .gitignore
└── README.md
```

---

## Author

**Mr. Girish Ramesh Kukreja (GK)** — Cybersecurity Researcher  
- GitHub: [@kukrejaagirish](https://github.com/kukrejaagirish)  
- LinkedIn: [Girish Ramesh Kukreja](https://www.linkedin.com/in/girish-ramesh-kukreja-a12b37365)  
- Email: `kukrejaagirish@gmail.com`
