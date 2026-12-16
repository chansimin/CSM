# Log: company-primer playbook, DayOne (trial-arch R1)

16 Dec 2026 · Punch · no web searches; evidence limited to 01-evidence-pack.md

## Files read
- /home/user/CSM/playbooks/primer.md
- /home/user/CSM/agents/punch/SKILL.md (Appendix A)
- /home/user/CSM/agents/boss/SKILL.md (insight test, headline shapes, checklist)
- /home/user/CSM/runs/trial-arch/R1/01-evidence-pack.md

## Pages opened (check_source.py, 3 of 3)
1. Zawya (Reuters), DayOne F-1 report: HTTP 200. US$512m H1 revenue, US$77.2m net loss, prior-year US$151.5m / US$12.6m all confirmed; page has no date ("on Monday"). DO20 upgraded Reported → Verified (figure); date given as Oct 2026 from the F-1 filing per Light Reading.
2. FourWeekMBA, customer concentration: HTTP 403. DO19 stays Reported; flagged "source page blocked" in text and table.
3. The Star, Johor financing: HTTP 200, dated 14 Oct 2026. RM15bn / US$3.67bn, US$2.4bn term loan + RM5.5bn Murabahah, and "expands on a previously granted RM15bil loan in 2025" confirmed. DO25 upgraded Reported → Verified, including RM30bn total.

## Corrections and calls vs the pack
- DO20: H1 loss conflict (77.2 vs Light Reading 81.9). Used the US$77.2m figure confirmed at Reuters; flagged the conflict as unresolved in the table and Gaps.
- DO39: the pack's "c.87% of DayOne revenue is Malaysia" rests on DO22, a lead. Not stated as fact; listed in Gaps as lead only.
- DealStreetAsia (DO17, DO28) marked * as a subscription outlet; the pack did not mark it.
- DO6 (GDS 19.4%) kept as a lead in the table note; DO5 (SoftBank Vision Fund, 2024) and DO15 (390 MW, superseded) not used.
- DO31 (Bloomberg Law*) used only in Gaps as leads, not as fact.
- Derived: Johor contracted 1,398 MW ÷ c.2.3 GW ≈ 61%, written as "roughly three-fifths" (mixed dates: Sep vs Oct 2026 marks). Speedmatrix 18 MW ÷ 2.3 GW ≈ 0.8%, consistent with "<1%".
- DO40 TNB fuel conflict carried into Risks; DO12 Batam MW conflict into Gaps.
- Internal items DO38 (US$7.8bn delayed loans, 17 Feb 2027 deadline) used and marked (internal). DO30 (Batam no facility debt) not used, since its "exposure" framing could point to our own deal activity.
- Confidentiality: no Vantage MEL1, no Vantage unconcluded deals, no frontier-lab references needed.

## Problems
- FourWeekMBA and TechNode both blocked (403), so FY2025 financials and customer concentration remain Reported. The F-1 itself was never retrieved, which is the single biggest gap.
- The Zawya page is undated, so the date is inferred.
- Word count is c.1,250 including table and link markup; the prose alone is within range.
- Producer (Word) step not run: the task asked for markdown only.
