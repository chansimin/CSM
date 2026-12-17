# Improvement ledger

Live view: Punch's agent hotel (Coach's room). Level = major version.

| Date | Agent | Version | Change |
|---|---|---|---|
| before 13 Dec 2026 | Boss | → 4.0 | Built through calibration rounds 1–5 (see agents/boss/references/examples.md) |
| 13 Dec 2026 | Auditor | → 0.1 | First draft: objective, sub-agents, status labels, severity, DOs A1–A10, DON'Ts Y1–Y7; test run 1 on Key Themes v2 |
| 13 Dec 2026 | Punch | → 0.1 | First draft: Scoper, Dispatcher, Coach, source intake, levels and upgrades |
| 13 Dec 2026 | Coach | → 0.1 | Created: final-version protocol, attribution, proposal thresholds |
| 13 Dec 2026 | Scout | → 0.1 | Source repository started: 48 sources (41 public from Key Themes v2, 7 Vantage and subscription) |
| 13 Dec 2026 | Visualiser | → 0.1 | Created: visual test, selection guide, DOs V1–V6, DON'Ts W1–W5, learning protocol; library seeded with 11 visuals |
| 13 Dec 2026 | Punch | 0.1 | Ledger in both places (user pick 7C); Visualiser added to the flows (placement pending Q9) |
| 13 Dec 2026 | Punch | 0.1 → 0.2 | New themes-doc flow with two approval gates (R1A); delta mode (R2A); audience set at scope; evidence cards, theme skeletons and visual specs as hand-off formats |
| 13 Dec 2026 | Auditor | 0.1 → 0.2 | Runs after Strategist on selected, load-bearing claims; Tagger + Disclosure merged; claims register (13 claims seeded); fact_diff.py for the second pass; delta mode |
| 13 Dec 2026 | Visualiser | 0.1 → 0.2 | One pass after Boss; early call only for theme-shaping frameworks (R3A, answers Q9 as 9B) |
| 13 Dec 2026 | Boss | 4.0 → 4.1 | Board Q&A prep added; change log limited to message elements |
| 13 Dec 2026 | Strategist (planned) | — | Trimmed to Theme builder + Red team; Calls tracker added; Insight writer → primer mode |
| 13 Dec 2026 | Keeper (planned) | — | Metrics script added |
| 13 Dec 2026 | Producer (planned) | — | Build scripts stored in the skill |
| 13 Dec 2026 | Auditor | 0.2 → 0.3 | Round 1 picks: Q1 confidentiality on request only · Q2 verdict first (2A) · Q3 3C · Q4 4C · Q5 5C, public sources in Scout's repository only | User picks |
| 13 Dec 2026 | Visualiser | 0.2 | Q10 = 10B (one visual per key message, only where faster than text) | User pick |
| 13 Dec 2026 | Producer | — → 0.1 | First stored build script: agents/producer/scripts/build_themes.py (content JSON → Word, charts, calls tracker, Q&A) | Trial 1 |
| 13 Dec 2026 | Auditor script | — | fact_diff: link pattern fixed; repeats labelled "more/fewer mentions" vs genuinely new facts | Trial 1 |
| 13 Dec 2026 | Scout | 0.1 → 0.2 | 22 public sources added from trial 1 | Trial 1 (source intake) |
| 13 Dec 2026 | Producer | 0.1 → 0.2 | Key-themes format = user's table layout: KEY MESSAGE · SUPPORTING STATEMENTS · EVIDENCE · SO WHAT, and KEY PREDICTIONS · KEY DEBATE · UPSWING ~ DOWNSWING TO MONITOR (build_themes_table.py) | User, trial 1 |
| 13 Dec 2026 | Visualiser | 0.2 | Optional, not a default step; no charts in the key-themes doc | User, trial 1 |
| 13 Dec 2026 | Boss | 4.1 | New element: Key debate (one sentence, both sides) | User, trial 1 |
| 13 Dec 2026 | Boss | 4.1 → 4.2 | Insight test I1–I5 learned from v2 vs trial 1 headlines; insight sharpening allowed within existing evidence; 9–11 examples per theme in key-themes docs | User, trial 1 review |
| 13 Dec 2026 | Strategist | planned → 0.1 | Draft skill: house views (labs vs hyperscalers; geography follows power; national programmes), lens checklist, previous-version check, 9–11 evidence target, key debate and calls tracker kept; Structural analyst pending S1 | User, trial 1 review |
| 13 Dec 2026 | Scout | 0.2 | Skill written: internal first, 12–15 cards per hypothesis, rule R1 on mis-attribution | Trial 1 |
| 13 Dec 2026 | Auditor | 0.3 | Internal evidence allowed (A9a); verification budget for 9–11 examples (A9d) | User, trial 1 review |
| 13 Dec 2026 | Keeper | planned | Internal evidence bank seeded with 18 Vantage examples from v2 | User, trial 1 review |
| 13 Dec 2026 | Strategist | 0.1 → 0.2 | S1A: Structural analyst sub-agent; lens set drafted (references/lenses.md), awaiting L1–L3 | User pick S1A |
| 13 Dec 2026 | Strategist | 0.2 → 0.3 | Lens set v1.0: 12 lenses (debt and equity/M&A/valuations split, L4A); scan all, theme 5–7, justify skips (L2A); five executive tests on every theme (L3A, default as L3 was skipped) | User picks |
| 13 Dec 2026 | System | v2 → v3 | Review 2: Visualiser out of default flow; Keeper before Scout; budgets (Scout ≤20 searches, Auditor ≤12 pages by direct fetch, target ≈110k); write-once rule (Strategist writes final examples, Boss rewrites messages only) | Review 2 |
| 13 Dec 2026 | Punch | 0.2 → 0.3 | Flows updated for v3; token budget per themes doc | Review 2 |
| 13 Dec 2026 | Auditor | 0.3 → 0.4 | A9d: 1–2 load-bearing claims per theme, ≤12 pages, direct fetch, internal claims vs tracker | Review 2 |
| 13 Dec 2026 | Strategist | 0.3 → 0.4 | Output budget: one-line lens scan and tests; examples written once in final form; delta mode | Review 2 |
| 13 Dec 2026 | Scout | 0.2 → 0.3 | Search budget ≤20, one-line cards, delta mode | Review 2 |
| 13 Dec 2026 | Auditor | 0.4 → 0.5 | check_source.py: page check by keyword grep (~1k tokens a page) replaces sub-agent fetches | v3 run |
| 13 Dec 2026 | Run | v3 | Delta from v2 + trial 1; 7 themes, 8 predictions; ~90k tokens (target 110k) | v3 run |
| 13 Dec 2026 | Scout | 0.3 → 0.4 | Source intake: 2 X posts (commentary) + WSJ primary; new 'Commentary and views' section | User via Punch |
| 13 Dec 2026 | Scout | 0.4 → 0.5 | Source intake: Morgan Stanley neocloud financing slide (via X); 7 cards X1–X7 | User via Punch |
| 13 Dec 2026 | Punch | 0.3 → 0.4 | Standing rule: no micro approvals; apply leans; Gate 1 off; user edits final product only | User |
| 13 Dec 2026 | Scout | R5 added | Paywalled or expert-call data used as a lead only; find a public source or leave it out | User |
| 14 Dec 2026 | Scout | R6 added | Site loop: when the user sends a link, scan the same site for relevant headlines (≤3 extra pages) | User |
| 14 Dec 2026 | Punch | 0.4 → 0.5 | Fast-brief flow (meeting prep); source-intake rules (paywall, site loop, X); house rules and system map as references; packaged as dist/punch.zip | User |
| 14 Dec 2026 | Punch | 0.5 → 0.5.1 | Inlined house rules, brief template and intake methods (claude.ai sync carried SKILL.md only) | Health check |
| 16 Dec 2026 | Punch / Scout / Strategist | 0.5.1 → 0.5.2 | X views tracker: accounts, views log V1–V6, question bank, sentiment gauge; Strategist red team uses it | User |
| 16 Dec 2026 | Punch / Librarian | Punch 0.5.2 → 1.0; Librarian 0.2 → 1.0 | Peer model with contract; four playbooks inline in Punch; intake, X tracker and gauge to Librarian; sub-agents Checker, Researchers, Coach; SYSTEM v4 | User (P1) |
| 17 Dec 2026 | Librarian / Punch | 1.0 → 1.1 each | Lease deal framework (9 deal-card blocks, 6 flag rules, 7 lessons) and tracker (comps table), public facts only; playbooks use it | User |
