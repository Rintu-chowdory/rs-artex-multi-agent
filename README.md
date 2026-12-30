# RS ARTEX Multi-Agent

A small multi-agent team design for a self-hosted ARTEX local lab.

This repository documents the agent roles, guardrails, and first-run checklist. It contains no secrets, tokens, passwords, private hostnames, evidence, or findings.

## Team

| Agent | Key | Job |
| --- | --- | --- |
| RS Lab Planner | `rs_lab_planner` | Turns the goal into at most 8 evidence-backed steps. |
| RS Recon Worker | `rs_recon_worker` | Read-only mapping of routes, stack, headers, and public API surface. |
| RS Web/API Worker | `rs_web_api_worker` | Checks agreed issue classes one at a time with evidence. |
| RS Verifier | `rs_verifier` | Independently re-proves or rejects candidate findings. |
| RS Report Writer | `rs_report_writer` | Writes the final report from verifier-confirmed findings only. |

## Guardrails

- Authorized targets only.
- Scope must be exact and approved before a run.
- Target gate on, Turbo off for lab runs.
- Read-only by default.
- State-changing requests need explicit operator approval.
- No credential guessing, brute force, destructive actions, persistence, or data exfiltration.
- Evidence or it did not happen: every finding needs exact request + response evidence.
- Never commit `.env`, API keys, tokens, passwords, cookies, traffic captures, or private findings.

## First run

Goal: re-verify a known low-severity error-disclosure finding, map the public API surface of the local lab target, and report only verifier-confirmed findings.

See [docs/first-run-checklist.md](docs/first-run-checklist.md).
