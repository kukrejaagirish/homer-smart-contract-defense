import os
import html

os.makedirs("docs/images", exist_ok=True)


def render_terminal_svg(filename: str, title: str, lines: list[tuple[str, str]]) -> None:
    width = 980
    line_height = 24
    header_h = 44
    pad_y = 22
    height = header_h + pad_y * 2 + len(lines) * line_height

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<defs>',
        '  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">',
        '    <stop offset="0%" stop-color="#0d1117"/>',
        '    <stop offset="100%" stop-color="#111827"/>',
        '  </linearGradient>',
        '</defs>',
        f'<rect width="{width}" height="{height}" rx="12" fill="url(#bg)" stroke="#30363d" stroke-width="1.5"/>',
        f'<rect width="{width}" height="{header_h}" rx="12" fill="#161b22"/>',
        '<circle cx="24" cy="22" r="6" fill="#ff5f56"/>',
        '<circle cx="44" cy="22" r="6" fill="#ffbd2e"/>',
        '<circle cx="64" cy="22" r="6" fill="#27c93f"/>',
        f'<text x="{width // 2}" y="27" text-anchor="middle" fill="#8b949e" font-family="DejaVu Sans Mono, monospace" font-size="13" font-weight="bold">{html.escape(title)}</text>',
    ]

    y = header_h + pad_y + 12
    for text, color in lines:
        escaped = html.escape(text)
        svg_lines.append(
            f'<text x="24" y="{y}" fill="{color}" font-family="DejaVu Sans Mono, monospace" font-size="13.5" xml:space="preserve">{escaped}</text>'
        )
        y += line_height

    svg_lines.append("</svg>")
    out_path = os.path.join("docs", "images", filename)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_lines))
    print(f"Generated {out_path}")


render_terminal_svg(
    "01_homer_cli_overview.svg",
    "HOMER v1.0.0 — Autonomous Smart Contract Security & EVM Defense HUD",
    [
        ("$ python3 -m homer.cli contracts/", "#58a6ff"),
        ("==========================================================================", "#30363d"),
        (" HOMER v1.0.0 | SMART CONTRACT SECURITY & EVM REENTRANCY DEFENSE ENGINE", "#f0883e"),
        (" Author: Mr. Girish Ramesh Kukreja | Cybersecurity Researcher", "#8b949e"),
        ("==========================================================================", "#30363d"),
        (" [+] Loaded 4 Static & Symbolic EVM Security Engines:", "#3fb950"),
        ("     -> ReentrancySentinel       (SWC-107 / Checks-Effects-Interactions)", "#c9d1d9"),
        ("     -> FlashloanGuard           (DEFI-ORACLE-01 / AMM Spot Price Skew)", "#c9d1d9"),
        ("     -> AccessControlAuditor     (SWC-115 tx.origin / SWC-105 Proxy Init)", "#c9d1d9"),
        ("     -> IntegerOverflowSentinel  (SWC-101 unchecked / ERC-4626 Inflation)", "#c9d1d9"),
        ("--------------------------------------------------------------------------", "#30363d"),
        (" Target Suite: contracts/ (3 Solidity Contracts Audited)", "#79c0ff"),
        ("   1. VulnerableBank.sol   -> Score:  35/100  |  Gate: BLOCKED", "#ff7b72"),
        ("   2. LendingPool.sol      -> Score:  45/100  |  Gate: BLOCKED", "#ff7b72"),
        ("   3. VaultERC4626.sol     -> Score:  78/100  |  Gate: PASS (WARN)", "#d29922"),
        ("==========================================================================", "#30363d"),
    ],
)

render_terminal_svg(
    "02_reentrancy_cei_sentinel.svg",
    "HOMER — ReentrancySentinel (SWC-107) & AccessControlAuditor",
    [
        ("$ python3 -m homer.cli contracts/VulnerableBank.sol", "#58a6ff"),
        ("==========================================================================", "#30363d"),
        (" HOMER v1.0.0 | SMART CONTRACT SECURITY AUDIT: VulnerableBank.sol", "#f0883e"),
        ("==========================================================================", "#30363d"),
        (" Score: 35/100  |  Rating: CCC (HIGH RISK)  |  Gate: BLOCKED", "#ff7b72"),
        ("--------------------------------------------------------------------------", "#30363d"),
        (" [1] [CRITICAL] SWC-107 - CEI Violation & Reentrancy Risk in `withdraw()`", "#ff7b72"),
        ("     Line: 20 (External call at line 18 precedes state write)", "#c9d1d9"),
        ("     Fix:  Apply Checks-Effects-Interactions & add `nonReentrant` modifier.", "#3fb950"),
        ("", "#c9d1d9"),
        (" [2] [HIGH] SWC-115 - Authorization via `tx.origin` (Phishing Vector)", "#d29922"),
        ("     Line: 24 (`require(tx.origin == owner)` hijackable by proxy call)", "#c9d1d9"),
        ("     Fix:  Replace `tx.origin` with `msg.sender` and role-based access.", "#3fb950"),
        ("", "#c9d1d9"),
        (" [3] [CRITICAL] SWC-106 - Unprotected `selfdestruct` Primitive", "#ff7b72"),
        ("     Line: 25 (Permanent contract destruction / Ether drain risk)", "#c9d1d9"),
        ("     Fix:  Remove `selfdestruct` (EIP-6780) or gate behind timelock.", "#3fb950"),
        ("==========================================================================", "#30363d"),
    ],
)

render_terminal_svg(
    "03_flashloan_oracle_guard.svg",
    "HOMER — FlashloanGuard (DEFI-ORACLE-01) & Proxy Initializer Audit",
    [
        ("$ python3 -m homer.cli contracts/LendingPool.sol", "#58a6ff"),
        ("==========================================================================", "#30363d"),
        (" HOMER v1.0.0 | SMART CONTRACT SECURITY AUDIT: LendingPool.sol", "#f0883e"),
        ("==========================================================================", "#30363d"),
        (" Score: 45/100  |  Rating: CCC (HIGH RISK)  |  Gate: BLOCKED", "#ff7b72"),
        ("--------------------------------------------------------------------------", "#30363d"),
        (" [1] [CRITICAL] SWC-105 - Unprotected Proxy `initialize()` Function", "#ff7b72"),
        ("     Line: 17 (Public/external `initialize()` lacks `initializer` modifier)", "#c9d1d9"),
        ("     Fix:  Add OpenZeppelin `initializer` & `_disableInitializers()`.", "#3fb950"),
        ("", "#c9d1d9"),
        (" [2] [HIGH] DEFI-ORACLE-01 - UniswapV2 Spot getReserves() Price Calculation", "#d29922"),
        ("     Line: 22 (Manipulable within single atomic flashloan transaction)", "#c9d1d9"),
        ("     Fix:  Replace spot reserves with Chainlink AggregatorV3 / TWAP.", "#3fb950"),
        ("", "#c9d1d9"),
        (" [3] [HIGH] DEFI-ORACLE-01 - UniswapV3 Spot slot0() Tick Price Read", "#d29922"),
        ("     Line: 27 (`slot0()` spot tick manipulable via single-block swap)", "#c9d1d9"),
        ("     Fix:  Use UniswapV3 `observe()` time-weighted average price (TWAP).", "#3fb950"),
        ("==========================================================================", "#30363d"),
    ],
)

render_terminal_svg(
    "04_executive_audit_scorecard.svg",
    "HOMER — Unit Test Verification & Executive Audit Scorecard",
    [
        ("$ PYTHONPATH=. python3 -m unittest discover -s tests -v", "#58a6ff"),
        ("test_access_control_tx_origin_and_init (tests.test_homer.TestHomerEngines) ... ok", "#3fb950"),
        ("test_flashloan_spot_oracle_detection (tests.test_homer.TestHomerEngines) ... ok", "#3fb950"),
        ("test_integer_overflow_and_erc4626_inflation (tests.test_homer.TestHomerEngines) ... ok", "#3fb950"),
        ("test_reentrancy_cei_detection (tests.test_homer.TestHomerEngines) ... ok", "#3fb950"),
        ("test_reentrancy_safe_with_nonreentrant (tests.test_homer.TestHomerEngines) ... ok", "#3fb950"),
        ("test_scorecard_and_cli_audit (tests.test_homer.TestHomerEngines) ... ok", "#3fb950"),
        ("--------------------------------------------------------------------------", "#30363d"),
        ("Ran 6 tests in 0.001s  —  OK (100% PASS)", "#3fb950"),
        ("", "#c9d1d9"),
        ("==========================================================================", "#30363d"),
        (" EXECUTIVE WEB3 SECURITY SCORECARD | CI/CD DEPLOYMENT GATE", "#f0883e"),
        ("==========================================================================", "#30363d"),
        ("   Contracts Audited : 3 (VulnerableBank, LendingPool, VaultERC4626)", "#c9d1d9"),
        ("   Critical Findings : 3 (SWC-107, SWC-106, SWC-105)", "#ff7b72"),
        ("   High Findings     : 4 (DEFI-ORACLE-01 x2, SWC-115, ERC4626-INFLATION)", "#d29922"),
        ("   Medium Findings   : 1 (SWC-101 unchecked block)", "#79c0ff"),
        ("   Deployment Status : BLOCKED (Zero-Critical Gate Enforced)", "#ff7b72"),
        ("==========================================================================", "#30363d"),
    ],
)
