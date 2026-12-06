#!/bin/bash
# Installation script for the Agentic AI two-day class (Modules 1 and 2).
#
# Usage: ./INSTALL.sh
#
# Creates a virtual environment (.venv) and installs the Module 1 and 2
# dependencies from requirements.txt.
#
# Overrides (environment variables):
#   VENV_DIR  where to create the venv (default: .venv)
#   PYTHON    interpreter to use        (default: python3.12)

set -euo pipefail

# Always run from the repo root so relative paths resolve.
cd "$(dirname "$0")"

VENV_DIR="${VENV_DIR:-.venv}"
PYTHON="${PYTHON:-python3.12}"
TESTED_PYTHON="3.12"

echo "=========================================="
echo "Agentic AI two-day class - Installation"
echo "=========================================="
echo ""
echo "Virtual env: $VENV_DIR"
echo ""

# Check the interpreter.
if ! command -v "$PYTHON" >/dev/null 2>&1; then
    echo "✗ $PYTHON not found. Install Python $TESTED_PYTHON or set PYTHON=/path/to/python."
    exit 1
fi

PY_VERSION="$("$PYTHON" -c 'import sys; print("%d.%d.%d" % sys.version_info[:3])')"
PY_MINOR="${PY_VERSION%.*}"
echo "✓ Using $PYTHON (Python $PY_VERSION)"
if [ "$PY_MINOR" != "$TESTED_PYTHON" ]; then
    echo "! Warning: this class is tested with Python $TESTED_PYTHON; continuing with $PY_MINOR"
fi

# Create the virtual environment if it does not exist.
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment in $VENV_DIR ..."
    "$PYTHON" -m venv "$VENV_DIR"
fi

# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

echo "Upgrading pip ..."
python -m pip install --upgrade pip >/dev/null

echo "Installing dependencies from requirements.txt ..."
python -m pip install -r requirements.txt

echo ""
echo "✓ Installation complete."
echo ""
echo "Next steps:"
echo "  1. source $VENV_DIR/bin/activate"
echo "  2. python verify_installation.py"
echo "  3. AGENT_MOCK_AWS=true python demos/module1_demo.py --section 4"
