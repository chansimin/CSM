# Trial 1 · Auditor pass 2 and run log

## Auditor v0.3 · Pass 2 (after Boss, Visualiser, Producer)
**Verdict: Ready after fixes.** Blockers 0 · Fix before board 0 · Notes 2.
- `fact_diff.py 01-scout-evidence-cards.md <docx>`: new figures in the doc (53 GW, 1,279 MW, 973 MW, 20 GW, 30%) all trace to source lines verified in pass 1. US$1bn is a scoring threshold in the calls tracker, not a fact. No figure changed.
- Visual figures (137/53 GW; MYR8.50/89.64; 1,546/1,279/973/710 MW) match pass-1 verified sources.
- **N1.** Four examples carry year-only dates (Transgrid proposal, DC-CFA2, Visakhapatnam, Korea 18.4 GW, OpenAI India). Refresh before board.
- **N2.** Some Reported examples were checked at search level only (CBRE, MIC, Korea Times, Light Reading, DCD, Bisnow, DealStreetAsia, CNBC, TechNode). Open before board if a theme leans on them.

## Boss self-check
Headlines 18–21 words, Shapes 1/2, no numbers; outlook conditional; no absolutes or hype found by script; two hypotheses labelled (P5, P7). Change log n/a (Boss wrote from the skeleton).

## Run log (rough token use)
| Stage | What ran | Est. tokens |
|---|---|---|
| Scout | 15 web searches → 34 evidence cards; 22 new sources added to repository | ~45k |
| Strategist | Skeleton + 7 scoreable calls | ~5k |
| Auditor pass 1 | 8 pages opened by a sub-agent (load-bearing only) + Transgrid PDF locally | ~155k (sub-agent) + ~8k |
| Boss + Visualiser | Content JSON; 3 charts + 1 table | ~12k |
| Producer | Stored build script | ~6k |
| Auditor pass 2 | Script only | ~3k |

Lesson for Coach: the fact-check sub-agent was the largest cost (~150k for 8 pages). Next time open 4–5 pages, and check the rest only if a headline rests on them.

## Coach observations (to confirm with the final version)
1. fact_diff "name" pattern is noisy when comparing markdown cards with Word; consider comparing numbers, dates and links only in pass 2.
2. Scout's search summaries mis-attributed two items (Aolani, Korea Herald link). Rule candidate for Scout: never card a figure that the search summary attributes to a third outlet without the link.
3. Gate 1 was skipped for the trial; the user reviews themes at the end.
