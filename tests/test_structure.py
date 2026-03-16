"""Tests for project structure."""

import importlib.util


def test_package_exists():
    """Test that task_manager package can be imported."""
    spec = importlib.util.find_spec("task_manager")
    assert spec is not None, "task_manager package should exist"


def test_cli_module_exists():
    """Test that cli module exists."""
    spec = importlib.util.find_spec("task_manager.cli")
    assert spec is not None, "task_manager.cli module should exist"
