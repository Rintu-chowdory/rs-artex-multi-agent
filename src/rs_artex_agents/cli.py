import argparse
import json
import re
import sys
from pathlib import Path

SECRET_RE = re.compile(r"(sk-[A-Za-z0-9_-]{16,}|sk-or-[A-Za-z0-9_-]{16,}|gsk_[A-Za-z0-9_-]{16,}|Bearer\s+[A-Za-z0-9._-]{20,})")
REQUIRED_ROLES = {"planner", "recon", "worker", "verifier", "reporter"}


def load_config(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate_config(config):
    errors = []
    guardrails = config.get("guardrails", {})
    for key in ("authorized_targets_only", "exact_scope_required", "target_gate", "read_only_default", "evidence_required"):
        if guardrails.get(key) is not True:
            errors.append(f"guardrail {key} must be true")
    if guardrails.get("turbo") is not False:
        errors.append("guardrail turbo must be false")
    agents = config.get("agents", [])
    roles = {a.get("role") for a in agents}
    missing = REQUIRED_ROLES - roles
    if missing:
        errors.append("missing roles: " + ", ".join(sorted(missing)))
    keys = [a.get("key", "") for a in agents]
    if len(keys) != len(set(keys)):
        errors.append("agent keys must be unique")
    for agent in agents:
        if not re.fullmatch(r"rs_[a-z_]+", agent.get("key", "")):
            errors.append(f"invalid agent key: {agent.get('key')}")
        if not agent.get("tools"):
            errors.append(f"agent {agent.get('key')} has no tools")
    if SECRET_RE.search(json.dumps(config)):
        errors.append("config appears to contain a secret")
    return errors


def artex_payloads(config, llm_profile_id):
    payloads = []
    for agent in config["agents"]:
        payloads.append({
            "create_agent": {"key": agent["key"], "name": agent["name"], "description": agent["description"]},
            "config": {"llm_profile_id": llm_profile_id, "enabled": True, "web_search": False, "interactive_shell": False},
            "tools": agent["tools"],
        })
    return payloads


def check_secrets(root):
    hits = []
    for path in Path(root).rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if SECRET_RE.search(text):
                hits.append(str(path))
    return hits


def main(argv=None):
    parser = argparse.ArgumentParser(prog="rs-artex-agents")
    sub = parser.add_subparsers(dest="command", required=True)
    p_validate = sub.add_parser("validate")
    p_validate.add_argument("--config", default="config/agents.json")
    p_payloads = sub.add_parser("payloads")
    p_payloads.add_argument("--config", default="config/agents.json")
    p_payloads.add_argument("--llm-profile-id", type=int, required=True)
    p_secrets = sub.add_parser("check-secrets")
    p_secrets.add_argument("--root", default=".")
    args = parser.parse_args(argv)

    if args.command == "validate":
        errors = validate_config(load_config(args.config))
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print("config ok: 5 agents, guardrails locked")
        return 0
    if args.command == "payloads":
        config = load_config(args.config)
        errors = validate_config(config)
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print(json.dumps(artex_payloads(config, args.llm_profile_id), indent=2))
        return 0
    if args.command == "check-secrets":
        hits = check_secrets(args.root)
        if hits:
            print("possible secrets in: " + ", ".join(hits), file=sys.stderr)
            return 1
        print("no obvious secrets found")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
