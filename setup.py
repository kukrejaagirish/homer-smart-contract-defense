from setuptools import setup, find_packages

setup(
    name="homer-smart-contract-defense",
    version="1.0.0",
    description="HOMER v1.0.0 — Autonomous Smart Contract Security, EVM Reentrancy & DeFi Flashloan Defense Engine",
    author="Mr. Girish Ramesh Kukreja",
    author_email="kukrejaagirish@gmail.com",
    packages=find_packages(),
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "homer=homer.cli:main",
        ],
    },
)
