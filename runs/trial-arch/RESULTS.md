# Architecture trial: agent chain (A) vs Librarian sub-agent + playbook (B) · 16 Dec 2026
Task (both): exec email, APAC DC activity 1–16 Dec 2026, ≤350 words, same spec and rules.

| | A: current chain | B: Librarian (sub-agent) + email playbook |
|---|---|---|
| Tokens | c.150k (one agent, 32 tool calls, 4 min) | c.185k (Librarian 109k + writer 76k; 21 tool calls, 3.6 min) |
| Searches / pages | 7 / 4 | 5 / 3 (writer capped at 1) |
| Factual errors in final | 0 (caught Stack value, NST attribution, Nscale wording) | 1 (Stack ">US$30bn", should be US$20–25bn; date 13 → 10 Dec) |
| APAC focus | Strong (pipeline 53/137 GW, MEL03, Johor) | Good, but two US neocloud items |
| New facts | Korea decree consultation 30 Dec | Digital Realty KUL12 14 MW (new competitor fact); c.12% of 2026 leasing has facility debt |
| Confidentiality | Used "a frontier AI lab exploring inference" (allowed for exec) | Left it out as possibly our unconcluded deal (more conservative) |
| Fit | Poor: no email flow; Boss rules clash with an email; 12-lens and 9–11 example rules had to be cut | Good: playbook fitted the task first time |

## Reading
- B fits the work better, but it was not cheaper: the second agent's start-up cost (c.25–30k) outweighed the hand-offs saved, and the pack passed one wrong figure that the writer had no budget to check (a trial-design limit: writer capped at 1 page).
- A's strength was its Auditor stage, not its structure.

## Fixes applied (Librarian 0.2, email playbook)
1. Figure-level verification before a card is Verified.
2. Small packs served in the playbook's own context; sub-agent only for intake, refresh and large packs.
3. Email playbook check step: 2–3 pages for load-bearing figures.
4. US items only with an APAC read-across.
Expected: B ≈ 90–110k for this email with A's accuracy (estimate, not measured).

# R1: company primer (DayOne), Librarian 0.2 sub-agent + primer playbook · 16 Dec 2026
| | Librarian pack | Primer writer | Total |
|---|---|---|---|
| Tokens | c.107k (20 tool calls) | c.77k (5 tool calls) | c.184k (budget ≈50k) |
| Work | 40 cards, 10 searches, 6 pages, 13 Verified | 3 pages checked, 2 figures upgraded to Verified, 5 corrections | 1,257 words |

## Quality (against house rules)
- Headlines pass the insight test (e.g. "US chip rules turned DayOne's China lineage into a lending condition").
- Key-numbers table: 7 of 9 rows Verified; conflicts flagged (H1 loss US$77.2m vs US$81.9m); paywalled items kept as leads; subscription marked.
- Confidentiality: internal Batam item left out as possibly hinting at our deals; internal BIS figure labelled.
- Slightly over length (1,257 vs 900–1,200 words).

## Reading
- Quality: good, best-structured output of the trials; the check step caught and labelled conflicts.
- Tokens: well over budget, but the writer used only 5 tool calls for 77k, so most of each agent's cost is fixed start-up overhead in this environment (estimated 50–55k per agent here). Two agents per job doubles it.
- Conclusion: keep Librarian as a sub-agent for building and maintaining the database (intake, refresh, pre-built packs, off the critical path), but run each playbook in Punch's own context reading Librarian's stores. Expected primer cost: one agent's overhead plus c.60–70k of work, about 110–125k here; in claude.ai the overhead differs (not measured).
