# v3 · Auditor v0.4 and run log · 13 Dec 2026

## Auditor · Verdict: Ready after notes. Blockers 0 (after fixes) · Fixes applied 6 · Notes 4
Checked at source with `scripts/check_source.py` (curl + keyword grep; ~1k tokens a page): 15 pages, 4 blocked (Axios, CNBC, Taipei Times, Data Centre Magazine → kept as Reported, named outlet).

**Fixes applied**
- v2 B1 · Applied Digital: "c.7% at par in June" not in source → cut; kept 8.5% coupon at 95.6% (The Tech Capital, verified).
- v2 B2 · Japan subsidy: Shulman says up to 50% for fully decarbonised DCs → reworded; "c.20% elsewhere" cut.
- R12 · US$489bn vs US$322bn AI debt and c.6% IG index: not found in Fortune page → cut; replaced by Natixis US$48bn (verified).
- O55 · Bridge DC bids 14–15x vs 18x: not in cited source → cut; Blackstone 7.0% cap rate kept (verified, Nov 2026).
- D1 · APAC 45% share of global DC M&A (Dealogic): not on cited page → cut (Scout rule R1 miss).
- GS Power rationale for Donghae: not in source → cut; SK Telecom 15 GW (verified) used in T6.
- Also cut (unsourced in v2): Johor 0.7% vacancy (no link), Lane Cove/Perth withdrawals (no link), O41 NVIDIA 10-Q US$32bn, O53 Crusoe re-cut (WSJ, no link), O30 GPU debt (blog only).

**Verified today:** STT GDC US$10.9bn EV, 82%, 75/25 · Stack sale on hold + delivery-contingent payments quote · Amazon 18–21bps · Applied Digital 8.5%/95.6% · transformer slots bought in advance · datacenterHawk +28–34% and Johor half NoVA · Korea 18.4 GW, US$650bn · SKT 15 GW · Japan up to 50%. Plus trial 1 verified set.

**Notes:** N1 internal figures follow v2 (tracker 2026 YTD); refresh from Keeper before board. N2 several year-only dates. N3 Malaysia 9 GW gas (The Star) and Daloopa are Reported. N4 Scout R1 missed again on D1: tighten.

## Second pass
`fact_diff.py` (all cards vs v3 docx): every new figure traces to a source verified today; US$1bn is a scoring threshold. No figure changed between Boss and Producer.

## Run log
| Stage | Work | Est. tokens |
|---|---|---|
| Keeper + Scout (delta) | 61 v2 cards extracted by script; 5 searches | ~25k |
| Strategist (Gate 1) | Lens scan, previous-version check, skeleton | ~15k |
| Auditor | 15 pages by script; register | ~20k |
| Boss | 2 new themes, 2 new predictions; kept rows reused | ~25k |
| Producer + pass 2 | Scripts | ~5k |
| **Total** | | **~90k** (trial 1 ~230k) |
