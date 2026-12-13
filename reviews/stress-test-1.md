# Stress test 1: agent system on the APAC key-themes question

**Question:** "What are the key themes in APAC for data centres in 2026? What are the key predictions for 2026?"
**Date:** 13 Dec 2026 · **Method:** a dry run. The question is walked through every agent on paper, using what happened on Key Themes v2 as the evidence. No new research was run.
**Token figures are rough, order-of-magnitude estimates,** for comparing designs, not for budgeting.

---

## 1. Verdict

The design is right; the order and the hand-offs are not yet optimal. The roster has more agents than a solo workflow needs, but each owns a real stage. Most of the waste sits in four places: research is checked before anyone knows what will be used, mechanical checks are done by reading instead of by script, the Word build is regenerated each time, and recurring documents are rebuilt from scratch instead of updated.

Fixing those four cuts a full run from roughly **300–350k tokens to roughly 110–150k**, and cuts your check-ins from about nine to three.

No new top-level agents are needed. Three small sub-agents would add real value (section 5).

---

## 2. Dry run, stage by stage

| # | Stage | What it does on this question | Rough tokens today | Problem found | Fix |
|---|---|---|---|---|---|
| 0 | **Punch** (scope) | Asks template, audience, length. Must also settle: does "predictions for 2026" mean the 2027 outlook, or a scorecard of what was predicted for 2026? | 2k | Audience is set late in practice, so confidentiality is applied at the end | Set audience at scope; every agent inherits it |
| 1 | **Scout** | 4 sub-agents (news, deals, policy, filings) research 2026 APAC | 120–160k | Split by source type, so the same story is found 2–3 times (AirTrunk IPO, Malaysia tariff). Starts from the web, not from the 48-source repository or the tracker | Split research by **theme hypothesis**; start from the repository and Keeper; hand off **evidence cards**, not prose |
| 2 | **Keeper** | Tracker figures: 6.15 GW, c.12% facility debt, lender counts | 5k | Percentages are worked out by reading, not by calculation | Add a **metrics script** (section 5) |
| 3 | **Auditor** pass 1 | Verifies evidence before Strategist | 80–100k | Verifies everything Scout found, including evidence that never makes the doc | Move after Strategist; verify **only selected, load-bearing** claims first |
| 4 | **Strategist** | Builds 6 recap and 8 outlook themes, red-teams them | 20–25k | 4 sub-agents overlap: Insight writer duplicates Boss on themes docs; Capital analyst is a lens, not a stage | Trim to **Theme builder + Red team**; Insight writer becomes primer mode |
| 5 | **Visualiser** (sketch) | Proposes visuals | 5k | Two passes (Q9 pick 9C) cost a full extra read of the doc | One pass after Boss; Strategist can call him early only for a framework that shapes a theme |
| 6 | **Boss** | Rewrite, change log, flags | 25–30k | The change log is the longest output and mostly confirms small edits | Log only changes to headlines, statements and so-whats; the rest as "passed" |
| 7 | **Auditor** pass 2 | Confirms no fact changed | 20–25k | An LLM reads both versions to compare numbers | **Script**: extract every number, %, currency, name and link from both versions and diff them; the LLM reviews only the differences |
| 8 | **Producer** | Word doc via python-docx | 20–30k | The build script was lost between sessions and has to be regenerated | **Store the build script in Producer's skill**; a run becomes "fill the template" |
| 9 | **Coach** | Final version vs output | 10k | Same as 7: reading instead of diffing | Script the diff; the LLM only classifies the changes |
| | **Total** | | **~300–350k** | | **~110–150k** |

---

## 3. Failure points we have already lived through

| Past rework | Does the new design stop it? | Gap |
|---|---|---|
| Evidence mixed into writing | Mostly: Scout forms no view, Boss changes no facts | Only if the hand-off is a fixed format. **Evidence cards** close it |
| Financing status guessed | Yes: Keeper rules (facility-first, never assume balance sheet) | Auditor must check the Keeper rules too, not just the sources |
| Style fixed only at the end | Yes: Boss runs before production | — |
| Same unverified items re-checked every version (Applied Digital, Japan subsidy, Microsoft c.2 GW…) | **No** | Add a **claims register**: Auditor's verdict per claim, with date, reused next run |
| Confidentiality applied late (frontier AI lab) | Partly | Set audience at scope (stage 0) |
| You orchestrate 9 steps by hand | No | **Three approval gates** instead of check-ins per agent |

---

## 4. Recommended changes

**Flow (themes doc):**
Punch (scope, audience) → Scout (evidence cards, by theme) → Keeper (metrics) → Strategist (skeleton) → **Gate 1: you approve the headlines** → Auditor (selected claims; claims register) → Boss → Visualiser → Auditor (fact diff by script) → Producer (stored template) → **Gate 2: you approve the final** → Coach (scripted diff).

**Delta mode for recurring documents:** when a previous version exists (Key Themes v2), Scout searches only for news since its date, Auditor re-checks only claims that are new or still "unverified", and Boss rewrites only the changed rows. This is the single biggest saving: on a refresh, roughly a third of a full run.

**Hand-off formats (the token savers):**
- *Evidence card:* claim · figure · entity · date · source · link · tier (primary / named press / unnamed / post) · tag (Vantage / public / subscription) · theme.
- *Theme skeleton:* headline · two supporting points · so what · evidence card IDs.
- *Visual spec:* form · data (card IDs) · highlight · takeaway title.

**Trims:**
- Strategist: four sub-agents become two (Theme builder, Red team). Capital and valuation becomes a checklist inside Red team; Insight writer moves to primer mode.
- Auditor: merge Tagger and Disclosure check into one "Tags and disclosures" step.
- Visualiser: one pass by default (revises my earlier 9C lean to 9B).

---

## 5. Missing pieces (sub-agents, not new agents)

| Proposed | Under | Why it matters for this question |
|---|---|---|
| **Calls tracker** | Strategist | Logs every outlook call with its conditions ("is likely to… depending on…") and scores it a year later. On this question it can answer "what did we predict for 2026, and were we right?", which builds board credibility |
| **Board Q&A prep** | Boss | Lists the five hardest questions a board member would ask about the doc, each with a one-line sourced answer. Cheap (~3k tokens), high value before a board read |
| **Metrics script** | Keeper | Computes tracker figures (shares, % facility debt, lender counts) by script, so every number is reproducible and Auditor can check the calculation, not just the source |

**Considered and not recommended:** a separate translator (Scout's filings sub-agent covers Korean and Japanese sources), a librarian agent (each repository already has an owner), and a separate data analyst (the metrics script covers it).

---

## 6. Open interpretation for the trial

"Key predictions for 2026" can mean:
- the **2027 outlook** (what we expect next), which is what Key Themes v2 does; or
- a **2026 scorecard**: what was predicted for 2026, and what actually happened.

The calls tracker makes the second possible. Both can sit in one document.
