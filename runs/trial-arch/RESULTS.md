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
