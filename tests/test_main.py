"""
Basic tests for OCTO-AGI main module
"""

import os
import subprocess
import sys
from pathlib import Path


# Get the project root directory (parent of tests directory)
PROJECT_ROOT = Path(__file__).parent.parent


def test_main_runs_without_error():
    """Test that main.py can run without errors."""
    result = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        text=True,
        cwd=PROJECT_ROOT
    )
    assert result.returncode == 0
    assert "OCTO-AGI" in result.stdout


def test_main_help():
    """Test that help option works."""
    result = subprocess.run(
        [sys.executable, "main.py", "--help"],
        capture_output=True,
        text=True,
        cwd=PROJECT_ROOT
    )
    assert result.returncode == 0
    assert "OCTO-AGI" in result.stdout


def test_main_version():
    """Test that version option works."""
    result = subprocess.run(
        [sys.executable, "main.py", "--version"],
        capture_output=True,
        text=True,
        cwd=PROJECT_ROOT
    )
    assert result.returncode == 0
    assert "0.1.0" in result.stdout or "0.1.0" in result.stderr
