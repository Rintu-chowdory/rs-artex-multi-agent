# Eigenen AI-Agenten schreiben

Ein ARTEX-Agent besteht aus 4 Teilen:

1. **Name + Key** — z. B. `RS Header Checker` / `rs_header_checker`
2. **Aufgabe** — ein klarer Job, nicht alles auf einmal
3. **Prompt/Regeln** — Scope, Guardrails, Ausgabeformat
4. **Tools** — nur die Tools, die er wirklich braucht

## Prompt-Vorlage

```text
Du bist RS Header Checker.

Aufgabe: Prüfe Security Header auf dem autorisierten Lab-Ziel und dokumentiere Evidence.

Regeln:
- Nur autorisierter Scope.
- Read-only.
- Target Gate an, Turbo aus.
- Keine Credential-Guessing, kein Brute-Force, keine destruktiven Aktionen.
- Jede Aussage braucht Request + Response Evidence.

Ausgabe: Ergebnis, Evidence, Severity-Vorschlag, offene Punkte.
Kandidaten sind keine Findings, bis der Verifier sie bestätigt.
```

## JSON für `config/agents.json`

```json
{
  "key": "rs_header_checker",
  "name": "RS Header Checker",
  "role": "worker",
  "description": "Prüft Security Header auf dem autorisierten Lab-Ziel und dokumentiert Evidence.",
  "tools": ["list_assets", "traffic_search", "traffic_get", "record_fact", "ask_operator"]
}
```

## Prüfen

```bash
PYTHONPATH=src python3 -m rs_artex_agents.cli validate --config config/agents.json
PYTHONPATH=src python3 -m rs_artex_agents.cli payloads --config config/agents.json --llm-profile-id 2
```

## In ARTEX anlegen

- Entweder in der ARTEX-Oberfläche unter **Agent** neuen Agenten erstellen und Prompt einfügen.
- Oder Muse sagen: „Erstelle Agent RS Header Checker mit dieser Aufgabe …“, dann lege ich ihn remote in ARTEX an.
