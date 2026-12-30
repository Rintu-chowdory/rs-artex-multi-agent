import json
from pathlib import Path

from rs_artex_agents.cli import artex_payloads, load_config, validate_config

ROOT = Path(__file__).resolve().parents[1]


def test_config_valid():
    config = load_config(ROOT / "config" / "agents.json")
    assert validate_config(config) == []
    assert len(config["agents"]) == 5


def test_payloads_have_no_secrets():
    config = load_config(ROOT / "config" / "agents.json")
    payloads = artex_payloads(config, llm_profile_id=2)
    text = json.dumps(payloads)
    assert "rs_lab_planner" in text
    assert "api_key" not in text
    assert "password" not in text.lower()
