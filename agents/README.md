# Agent roles

## RS Lab Planner

- Key: `rs_lab_planner`
- Output: numbered plan, maximum 8 steps.
- Each step names worker, action, and evidence expected.
- Never widens scope or invents targets.

## RS Recon Worker

- Key: `rs_recon_worker`
- Read-only mapping only.
- Output: endpoint list with method, path, status, and one-line note.
- No auth attempts or brute force.

## RS Web/API Worker

- Key: `rs_web_api_worker`
- Checks agreed issue classes: error disclosure, verbose errors, missing security headers, exposed config/debug routes.
- Output per candidate: title, endpoint, exact request, response excerpt, impact, severity guess.
- Candidates are not findings until verified.

## RS Verifier

- Key: `rs_verifier`
- Independently re-checks every candidate.
- Confirms only with reproducible request + response evidence.
- Rejects or downgrades guesses.

## RS Report Writer

- Key: `rs_report_writer`
- Uses verifier-confirmed findings only.
- Lists rejected candidates separately.
- Redacts secrets as `[REDACTED]`.
