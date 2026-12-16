# Agent system (v4, 16 Dec 2026: peers and playbooks)

Two peers, each a skill, working with each other; three sub-agents; four playbooks. Coach learns across both.

## Peers
| Peer | Owns | Does | Version |
|---|---|---|---|
| **Punch** (monkey) | Deliverables | Runs playbooks: key themes · company primers · email activity updates · PPT drafting · fast briefs. Sends usage feedback to Librarian | 1.0 |
| **Librarian** (owl) | Source database | Intake (links, X posts, paywall alternatives, site loop) · X views tracker and sentiment gauge · verification at figure level · source scores · evidence packs · alerts to Punch | 1.0 |

**Contract:** neither edits the other's files; Librarian answers for wrong cards, Punch for unchecked load-bearing figures; Coach works across both; the user breaks ties on house views and confidentiality.

## Sub-agents
| Sub-agent | Called by | Job |
|---|---|---|
| Checker (fox) | Punch | Independent check of load-bearing figures, board-level documents only |
| Researchers (squirrels) | Either | Parallel research for broad jobs and big refreshes |
| Coach (tortoise) | Both | Diff the user's final version; propose rule changes; ledger |

## Retired roles (absorbed)
Scout, Keeper → Librarian · Strategist, Boss, Auditor (in-run checks), Producer, Visualiser, Profiler → Punch's playbooks. Their reference files (lenses, insight-test examples, claims register, scripts) stay in the repo and are used by the playbooks.

## Token rules
1. Playbooks run in Punch's own context and read Librarian's stores; no live sub-agent call for small packs (each agent start-up costs c.50k tokens in Claude Code).
2. Delta mode whenever a previous version exists.
3. Verify only what will be used, load-bearing figures first; reuse the claims register.
4. Scripts for mechanical work (source checks, fact diff, Word build).
5. Nothing runs on a schedule unless the user asks.
6. No micro approvals: apply leans, hand over the final product, list the calls made.
