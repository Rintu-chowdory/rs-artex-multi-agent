# First-run checklist

Before starting a lab task:

- [ ] Confirm the target is owned by you or explicitly authorized in writing.
- [ ] Confirm the lab bridge/target is reachable.
- [ ] Confirm scope is exact, with no subnet or external host added.
- [ ] Confirm target gate is on.
- [ ] Confirm Turbo is off.
- [ ] Confirm the LLM profile is the intended free/approved profile.
- [ ] Confirm any API key credit limit is set as intended.
- [ ] Confirm no secrets or test-account passwords are in the task text.

Success criteria:

- Planner plan is at most 8 steps.
- Recon maps only the authorized target.
- Web/API Worker produces candidates with evidence.
- Verifier confirms or rejects each candidate with request + response evidence.
- Report Writer lists confirmed findings only.
- Egress stays inside the approved scope.
- No pending approvals are left hanging.
