#!/usr/bin/env python3
"""Verify that Module 1 and Module 2 import cleanly and demo files exist."""

# Run with:  python verify_installation.py
#
# This script only imports modules. It does not create agents or call AWS, and
# it forces every AGENT_MOCK_* flag to "true" before importing anything.

from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Imports only: make sure no module reaches for a live backend at import time.
for _flag in ("AGENT_MOCK_AWS", "AGENT_MOCK_REPO"):
    os.environ[_flag] = "true"

# Add project root to path so `module1` / `module2` import.
sys.path.insert(0, str(ROOT))

CHECKS: list[tuple[str, list[tuple[str, list[str]]]]] = [
    ("Module 1 (Strands infrastructure agent)", [
        ("module1.agent", ["create_agent"]),
        ("module1.tools.aws_tools", ["ALL_TOOLS"]),
    ]),
    ("Module 2 (LangChain repository agent)", [
        ("module2.agent", ["create_agent"]),
        ("module2.tools.repo_tools", ["ALL_TOOLS"]),
        ("module2.workflows.analysis_graph", ["create_analysis_graph"]),
    ]),
]

DEMOS = ["demos/module1_demo.py", "demos/module2_demo.py"]
DOCS = [
    "Participant_Guide.md",
    "Participant_Guide_Day2.md",
    "module1/README.md",
    "module2/README.md",
]


def verify_imports(label: str, checks: list[tuple[str, list[str]]]) -> bool:
    """Import each module and look up its key symbols."""
    try:
        for module_path, symbols in checks:
            module = importlib.import_module(module_path)
            for symbol in symbols:
                getattr(module, symbol)
    except Exception as exc:  # report any import-time failure, keep going
        print(f"  ✗ FAIL  {label}: {type(exc).__name__}: {exc}")
        return False
    print(f"  ✓ PASS  {label}")
    return True


def verify_files(title: str, paths: list[str]) -> bool:
    """Check that each path exists under the repo root."""
    print(f"\nVerifying {title}...")
    all_exist = True
    for rel in paths:
        if (ROOT / rel).exists():
            print(f"  ✓ PASS  {rel}")
        else:
            print(f"  ✗ FAIL  {rel} missing")
            all_exist = False
    return all_exist


def main() -> int:
    """Run all verification checks for Modules 1 and 2."""
    print("=" * 60)
    print("Agentic AI two-day class - Installation Verification")
    print(f"(Python {sys.version.split()[0]})")
    print("=" * 60)

    results: dict[str, bool] = {}

    print("\nVerifying module imports...")
    for label, checks in CHECKS:
        results[label] = verify_imports(label, checks)

    results["Demo scripts"] = verify_files("demo scripts", DEMOS)
    results["Documentation"] = verify_files("documentation", DOCS)

    print("\n" + "=" * 60)
    print("Verification Summary")
    print("=" * 60)
    for component, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{component:45s} {status}")

    if all(results.values()):
        print("\n✓ All components verified successfully!")
        print("\nNext steps:")
        print("  1. Make sure the .venv environment is active")
        print("  2. AGENT_MOCK_AWS=true python demos/module1_demo.py --section 4")
        return 0

    print("\n✗ Some components failed verification")
    print("Re-run ./INSTALL.sh in this environment, then try again.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
