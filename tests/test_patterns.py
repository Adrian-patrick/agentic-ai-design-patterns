"""Smoke tests for the pattern implementations.

Every pattern folder contains its own package named ``agentic_system``, so each
pattern is checked in a separate subprocess started with that folder as the
working directory. The checks import the pattern's ``main`` module and call
``build_graph()`` and ``build_deps()``. Dummy Azure OpenAI settings are supplied
so configuration code runs, but no model is called and no network access is
needed.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
PATTERNS_DIR = REPO_ROOT / "patterns"

PATTERN_DIRS = sorted(p for p in PATTERNS_DIR.iterdir() if p.is_dir())

DUMMY_ENV = {
    "AZURE_OPENAI_ENDPOINT": "https://example.openai.azure.com/",
    "AZURE_OPENAI_API_KEY": "dummy-api-key",
    "AZURE_OPENAI_API_VERSION": "2024-02-01",
    "AZURE_OPENAI_CHAT_DEPLOYMENT_NAME": "dummy-deployment",
}

IMPORT_CHECK = """
import main
from agentic_system import graph

graph.build_graph()
graph.build_deps()
"""


def test_at_least_twenty_patterns_found():
    assert len(PATTERN_DIRS) >= 20, (
        f"Expected at least 20 pattern folders in {PATTERNS_DIR}, "
        f"found {len(PATTERN_DIRS)}"
    )


@pytest.mark.parametrize(
    "pattern_dir",
    PATTERN_DIRS,
    ids=[p.name for p in PATTERN_DIRS],
)
def test_pattern_imports_and_builds_graph(pattern_dir):
    assert pattern_dir.is_dir(), f"{pattern_dir} is not a directory"

    env = os.environ.copy()
    env.update(DUMMY_ENV)
    env["PYTHONDONTWRITEBYTECODE"] = "1"

    result = subprocess.run(
        [sys.executable, "-c", IMPORT_CHECK],
        cwd=pattern_dir,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )

    assert result.returncode == 0, (
        f"Pattern '{pattern_dir.name}' failed with exit code "
        f"{result.returncode}\n"
        f"--- stdout ---\n{result.stdout}\n"
        f"--- stderr ---\n{result.stderr}"
    )


@pytest.mark.parametrize(
    "pattern_dir",
    PATTERN_DIRS,
    ids=[p.name for p in PATTERN_DIRS],
)
def test_pattern_has_readme(pattern_dir):
    readme = pattern_dir / "README.md"
    assert readme.is_file(), f"Missing README.md in {pattern_dir}"
