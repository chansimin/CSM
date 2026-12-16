# Trial arm A · log · 16 Dec 2026

## Counts
- Web searches: 7 (cap 8), standard mode
- Pages opened (Auditor, check_source.py): 4 distinct pages (6 script calls: The Edge ×2, CNBC 403 ×1, Digital Policy Alert ×1, Taipei Times ×2); cap 5
- Files read: 13 (SYSTEM.md; SKILL.md for punch, scout, strategist, auditor, boss; 01-cards-v2-base.md; 02-cards-delta.md; internal-evidence.md; claims-register.md; sources.md; x-views-tracker.md; head of check_source.py)
- Files written: 01-scout.md, 02-strategist.md, 03-auditor.md, email.md, log.md
- Email length: 349 words excluding URLs (subject included)

## Problems following the chain
1. **No flow for an email/digest.** Dispatcher defines themes-doc and primer flows only ("digest" appears only in Scoper's template list). Used the themes-doc flow as nearest; skipped Keeper (status "planned"), Producer, Gate 2 and Coach; no second-pass fact_diff.py (Boss wrote from the skeleton; there was no audited prose to diff).
2. **Stage specs sized for themes docs.** Scout's 12–15 cards per theme hypothesis, Strategist's 12-lens scan, 9–11 examples per theme, previous-version check and predictions table do not fit a 350-word email. Abbreviated as the task asked; skips logged in 02-strategist.md.
3. **Boss role conflict.** Boss is a rewriter ("adds no facts", "no numbers in headlines", rewrites messages, not examples) with no email template. Here it had to write the email, and the spec needs bold numbers. Followed the output spec; applied Boss style rules (D1, D9, X2, British spelling) to the prose.
4. **Error in reused cards.** Delta card D5 (and Scout S1) said Stack APAC "sought >US$30bn", dated 13 Dec. The source says US$20–25bn including debt, 10 Dec. The register's "Verified" entry covered the hold, not the figure. Caught by Auditor. Reusing cards without re-checking the figures carries risk.
5. **Attribution slip at Boss.** The first draft cited NST for the RM89.64/kW figure, which comes from Bernama via Developing Telecoms (Scout R1). Fixed before final. No Auditor second pass would have caught it if fact_diff had been run against cards only.
6. **Blocked page.** CNBC returned 403; verified via Taipei Times (Bloomberg) instead. That check also corrected "restart Q1 2027" to "financing expected to close Q1 2027".
7. **Write-scope conflict.** Scout (add new sources to sources.md) and Auditor (record verdicts in claims-register.md) must edit shared files; the trial forbids it. The updates are proposed in 01-scout.md and 03-auditor.md instead.
8. **Thin window.** Searches surfaced few items dated 1–16 Dec (most hits were Sep–Nov: STT GDC close, Keppel Tokyo, NEXTDC stake, AirTrunk SYD3). Reused cards carried most of the email.
9. **Ambiguity:** X-tracker rule allows "report page shared on X" as Reported, but the trial spec says leave paywalled report-page figures out. Followed the trial spec (Citi figure cited from TIKR only).
