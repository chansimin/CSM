# X views tracker: sources, questions and market sentiment

Owner: Scout (intake) · Strategist (uses the question bank and sentiment in key debates and red team) · Punch (fast briefs).
Purpose: (1) keep the X accounts worth following, (2) learn from the questions analysts ask and how they reason, (3) track sentiment on AI labs, hyperscalers, neoclouds and AI credit over time.
Rule: a post is never the sole source for a figure. A shared report page (e.g. a bank's first page) can be cited as "<bank> Research (report page shared on X)", Reported.

## 1. Accounts
| Handle | Who | Good for | Signal type | Reliability |
|---|---|---|---|---|
| @carlquintanilla | CNBC anchor | Quotes from WSJ/bank notes on AI capex and credit | Relay of named research | High (relays named sources; check the original) |
| @shanumathew93 | Energy/infra analyst | Power, megaproject delivery risk, developer quality | Own view | Medium (view, not data) |
| @smallcapsnipa | Investor account | Sell-side slides (e.g. Morgan Stanley AI credit) | Relay of report pages | Medium (check the slide's date and source) |
| @pequityresearch | Equity research digest | Expert-call takeaways (hyperscaler capacity by workload) | Relay of paywalled expert calls | Low-medium (lead only) |
| @theinformation | The Information | Scoops on neocloud funding and AI deals | News (paywalled) | High (find a public pick-up) |
| @G2AIStack | AI-stack research digest | Sell-side initiations and key Q&A on labs | Relay of report pages, as question-led takeaways | Medium (check the report page) |
| @SemiAnalysis_ / @dylan522p | SemiAnalysis | AI compute and data-centre capacity models, neocloud economics | Own research (much paywalled) | High (candidate) |
| @BenBajarin | Creative Strategies | Hyperscaler capex frameworks | Own view | Medium-high (candidate) |
| @dnystedt | Dan Nystedt | Taiwan/Asia semis and supply-chain news | Relay of news, Asia focus | Medium-high (candidate) |
| @mingchikuo | Ming-Chi Kuo | GPU/server supply-chain estimates | Own estimates | Medium (candidate) |
| @jukan05 | Korea/Asia semis account | Memory and Korea supply-chain leaks | Rumour-level | Low (lead only, candidate) |
| @rwang07 | Ray Wang | US–China chip policy, export controls | Own view | Medium (candidate) |
| @lisaabramowicz1 | Bloomberg | Credit markets, AI debt | Journalist | High (candidate) |
| @tracyalloway | Bloomberg (Odd Lots) | Private credit, financing structures | Journalist | High (candidate) |
| @Doomberg | Energy newsletter | Power and gas views | Own view | Medium (candidate) |
| @DCDnews | DatacenterDynamics | Data-centre news | News | High (candidate) |
| @datacenterhawk | datacenterHawk | Leasing and absorption data | Data provider | High (candidate) |
| @dcbyte | DC Byte | Supply and pipeline data (subscription*) | Data provider | High (candidate) |
| @EricFlaningam | AI-infra writer | Compute and infra primers | Own view | Medium (candidate) |

Candidates were found by Librarian on 16 Dec 2026 (accounts confirmed to exist; activity and relevance to be confirmed on first useful post). Promote to core after two useful posts; retire after 90 days with none.

## 2. Views log
Stance codes (sentiment toward the subject's ability to fund and sustain AI capacity demand): ++ strongly positive · + positive · 0 mixed · − negative · −− strongly negative.

| ID | Date | Handle | Subject | Stance | Key question asked | Thought process (how they reasoned) | Data points | Used in |
|---|---|---|---|---|---|---|---|---|
| V1 | 11 Dec 2026 | @carlquintanilla (WSJ, Wells Fargo) | AI credit | − | Is AI credit risk about price or timing? | Moves from cost of capital to execution: projects fail on delivery dates, not spreads | "the issue is moving from the cost of funding to the timing of project execution" | T3, P1 debate |
| V2 | 13 Dec 2026 | @shanumathew93 | Megaprojects / developers | − | Were the stalls predictable? | Risk-adjust by sponsor experience: many megaprojects are run by developers new to the asset class | — | Red team (P3) |
| V3 | 24 Nov 2026 (data) | @smallcapsnipa (Morgan Stanley) | Neoclouds, AI credit | − | How will neoclouds fund 2027? | Follows structure, not volume: secured chip-backed loans, delayed-draw loans matched to contracts, SPV ring-fencing, then credit support from higher-rated counterparties | c.US$20bn AI leveraged loans 2027E; CoreWeave 2031 spread c.600 → 1,100–1,200bp | T2, T3 |
| V4 | 13 Dec 2026 | @pequityresearch (WK expert call) | Hyperscalers (Microsoft) | + | What drives hyperscaler power demand? | Splits capacity by workload: inference grows fastest, so capacity follows where inference is served | Inference 1.1 → 4.1 GW (end-2024 to end-2026); general cloud 4.8 → 8.3 GW (lead only) | Lead; P7 context |
| V5 | 12 Dec 2026 | @theinformation | Neoclouds (Lambda) | − | Will equity fund neoclouds that depend on one lab? | Prices customer concentration: backlog quality over backlog size | Blackstone and Coatue passed; US$4bn round at US$14.5bn; Anthropic US$35bn of US$50bn backlog | T4 |
| V6 | 16 Dec 2026 | @G2AIStack (Citi Research) | AI labs (Anthropic) | ++ | What growth outlook supports the valuation? (Q&A format) | Valuation rests on enterprise adoption and falling compute cost; compute supply and delivery named as key risks | Public facts only (TIKR): Citi Buy, US$185 PT, highest of the initiations; 21 analysts, average PT c.US$135; consensus revenue US$54.6bn (2026) → US$233bn (2028). Report-page detail kept out of the repo (paywalled) | Gauge |
| V7 | 15 Dec 2026 | @pequityresearch (BofA survey) | AI labs (enterprise share) | ++ | Which provider do enterprises pick as primary? | Survey of 110 enterprise AI decision makers (67% with >US$1bn sales): primary-provider share as a proxy for demand concentration | Anthropic 56%, Microsoft 25%, OpenAI 13%, Google 3% (lead only; no public copy found) | Gauge |

## 3. Question bank (learn from these)
Questions analysts ask that we should ask of our own themes. Strategist runs the relevant ones through the red team.
1. Is the risk about price or timing? (V1) → test every financing theme for delivery-date risk, not just spread.
2. Who is running the project, and have they done it before? (V2) → sponsor track record as a filter on pipeline.
3. What structure makes the debt work: collateral, contract match, ring-fence, credit support? (V3)
4. Which workload drives the capacity, and where must it sit? (V4) → inference vs training drives location.
5. How concentrated is the backlog, and who stands behind the biggest contract? (V5)
6. What share of a lab's future compute is still uncontracted, and who will supply it: hyperscalers, neoclouds or the lab directly? (V6)
7. What is the lab's margin lever, and does it shift capacity from short-term rental to long-term direct leases? (V6)
8. Which model providers do enterprises choose as primary, and does that concentrate demand in fewer labs? (V7)

## 4. Sentiment gauge (update with every new view)
| Subject | Now | Trend | Latest drivers |
|---|---|---|---|
| AI labs (Anthropic) | ++ (equity) / 0 (credit) | ↑ equity | Sell-side initiations at Buy (Citi US$185, MS US$175, Bernstein US$140); enterprise surveys show Anthropic as most-chosen primary provider (BofA, lead); risks: compute supply, delivery slippage, cash burn |
| Hyperscalers | + | → | Capacity still scaling (Microsoft c.12 → 38 GW by 2032); capex above operating cash flow for Amazon, Oracle, Alphabet |
| Neoclouds | −− | ↓ | Equity passes (Lambda), unsecured spreads doubled (CoreWeave), project stalls (Nscale) |
| AI credit overall | − | ↓ | Selective, not closed: contract-backed debt clears near 7–8%; unsecured junk at 16–18%; timing risk |

**Read-across for APAC (house view check):** lab equity strength + neocloud credit weakness supports our view that labs are direct buyers but hyperscalers and creditworthy intermediaries remain the financing channel. Watch for labs shifting from rented to direct long-term capacity: that would raise direct lab leasing in APAC.
