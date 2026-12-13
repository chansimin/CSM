# Agent system (v3, after trial 1 and review 2, 13 Dec 2026)

Managed by **Punch** (Chief of Staff). Coach runs continuous improvement.

## Roster
| Agent | Sub-agents | Status |
|---|---|---|
| Punch | Scoper (template, audience, length) · Dispatcher · Coach · Source intake | v0.2 draft |
| Scout | Internal first, then repository, then search; 12–15 cards per theme hypothesis | v0.2 |
| Keeper | Tracker custodian · **Metrics script** (new) | planned |
| Profiler | Structure mapper · Asset census · Business model and funding · Announcements | planned |
| Strategist | Theme builder · Structural analyst · Red team (capital and valuation checklist) · Calls tracker. 12 lenses, five executive tests, previous-version check, house views | v0.3 draft |
| Auditor | Source verifier · Consistency checker · Tags and disclosures · Second pass (fact-diff script) · Claims register · Confidentiality screen (on request) | v0.3 |
| Boss | Themes mode (insight test, 9–11 examples) · Primer mode · Board Q&A prep · Key debate | v4.2 |
| Visualiser | Message-to-visual matcher · Framework builder · Chart and table specifier · Library keeper. **Optional** | v0.2 draft |
| Producer | Key-themes table doc (`build_themes_table.py`) · Primer layouts (`build_themes.py`) | v0.2 (scripts) |
| Coach (in Punch) | Final-version diff (script) · Attribution · Proposals · Ledger | v0.1 |

## Themes doc flow
Punch → Keeper → Scout → Strategist → Auditor → Boss → Auditor (script) → Producer → **Gate 2** → Coach. Visualiser only on request. **No micro approvals:** agents apply their leans; the user edits the final product (Gate 2) and Coach learns from the diff.

## Token rules
1. Delta mode whenever a previous version exists.
2. Pass evidence cards, skeletons and specs between agents, not prose.
3. Verify only what will be used, load-bearing claims first; reuse the claims register.
4. Use scripts for mechanical checks (fact diff, metrics, Word build).
5. Nothing runs on a schedule unless the user asks.
6. Each agent writes once: Strategist writes examples in final point-then-proof form; Boss rewrites messages, not examples.
7. Budgets per themes doc: Scout ≤20 searches · Auditor ≤12 pages opened · target ≈110k tokens.
