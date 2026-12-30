#!/usr/bin/env sh
set -eu
PYTHONPATH=src python3 -m rs_artex_agents.cli validate --config config/agents.json
PYTHONPATH=src python3 -m rs_artex_agents.cli check-secrets --root .
python3 -m pytest -q
