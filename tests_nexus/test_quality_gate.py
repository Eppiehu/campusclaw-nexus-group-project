"""Deployment-only and documentation-only PRs must receive the required CI check."""
from pathlib import Path

import yaml


def test_every_pull_request_receives_the_gate():
    path = Path(__file__).resolve().parents[1] / ".github/workflows/nexus.yml"
    workflow = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    trigger = workflow["on"]["pull_request"] or {}
    assert "paths" not in trigger and "paths-ignore" not in trigger, (
        "Path filters can skip the required checks on deployment-only PRs"
    )
