"""Setup configuration for Task Manager."""

from setuptools import setup, find_packages

setup(
    name="task-manager",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "task=task_manager.cli:cli",
        ],
    },
    python_requires=">=3.11",
)
