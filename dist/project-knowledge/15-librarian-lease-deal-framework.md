# Lease and financing deal framework (Librarian · v1.0 · 17 Dec 2026)

Learnt from the Raylan Finance (TeraWulf / Anthropic / Google) deal. Use it to (1) read any lease or lease-financing article, (2) fill a deal card, (3) raise flags.

## A. Deal card fields (fill what the source gives; "n/d" if not disclosed)
| Block | Fields | Why it matters |
|---|---|---|
| 1. Deal | Issuer/borrower · sponsor · instrument (HY bond, ABS, loan, PP) · size · rating · coupon / issue price / yield · tenor and call · arrangers · date | The price of the risk; the market mark |
| 2. Project | Site · MW (critical IT) by building · RFS by phase · utility agreement (MW, effective date) · EPC and GMP status | Delivery risk sits here |
| 3. Tenant and lease | Tenant(s) and credit · % preleased · lease type (**absolute NNN vs modified gross**) · term (and from when it starts) · extensions · escalators · contracted revenue · NOI margin · rent linked to debt or cost? | Lease type sets NOI margin (NNN 98–100% vs modified gross c.85%) and who carries opex |
| 4. Delivery and termination | Rent credits for delay (from day X) · termination window if late (days after milestone) · outage, casualty, change-of-control rights · termination for convenience? | The pre-completion gap is where backstops usually do not reach |
| 5. Credit support | Provider · form (**guarantee vs termination fee vs novation option**) · when effective (signing, RFS, final hall) · cap and declining schedule · lock-outs · fall-away triggers (e.g. tenant BBB+/Baa1 from two agencies) · cost of support (cash, warrants) and who pays | A "backstop" is rarely a guarantee of rent or bonds; know what it pays and when |
| 6. Tenant financing support | Interest support or rent subsidy · formula (share of coupon above a floor, up to a cap) · recourse for bondholders · does it survive refinancing? · rebates to the tenant on refi | Makes the deal financeable now, adds refi risk later |
| 7. Debt structure | LTC (cash and face basis) · DSCR target and rating-agency DSCR **with vs without support** · amortisation (sculpted, % left at maturity) · excess-cash-flow sweep · collateral and guarantees · **bond tenor vs lease term** | Tenor mismatch = takeout risk |
| 8. Economics | Construction cost/MW (narrow budget) vs fully loaded cost/MW (incl. interest, reserves, support costs) · average NOI vs stabilised NOI · yield caveats | Avoid comparing narrow and fully loaded costs, or average with stabilised yields |
| 9. Comparables | Spread vs the closest deals (same tenant, same backstop, same lease type) | Shows what the market charges for each structural feature |

## B. Flag rules (raise when an article mentions any of these)
- **[NEW STRUCTURE]** a structure we have not seen: hyperscaler backstop of a lab lease; tenant interest support; rent linked to debt; novation rights; warrants as support fee.
- **[RISK TRANSFER]** who carries delivery, opex, refi or tenant-credit risk changes: modified gross vs NNN; pre-completion termination rights; support effective only at RFS/final hall; support not following a refinancing.
- **[PRICING MARK]** a priced deal with coupon/yield/OID and a tenant or backstop we can compare: add to the comps table.
- **[LAB CREDIT]** an AI lab as direct tenant: what credit enhancement was needed (hyperscaler, vendor, sponsor, subsidy)?
- **[REFI RISK]** bond tenor much shorter than lease term; large share of principal at maturity; subsidy or backstop that falls away.
- **[APAC READ-ACROSS]** say how the structure could show up in APAC (e.g. lab-direct leases in Japan, Korea, Australia; lender terms in Johor).

## C. Lessons (from a US lab-lease financing, Dec 2026; public facts only)
1. **A hyperscaler backstop is not a guarantee.** In the TeraWulf / Anthropic deal, Google offers a lease-termination fee paid into a designated account, not a guarantee of the rent stream or the notes (Blockspace, Dec 2026).
2. **The gap is pre-completion.** Check when support becomes effective (signing, RFS, final hall) against the tenant's termination rights if delivery is late.
3. **Tenant subsidies can set the price.** Where a tenant shares interest cost, investors may price to the top of the support band, so the yield is not a clean mark of stand-alone tenant risk.
4. **Support can be load-bearing.** Ask for rating-agency DSCR with and without the support.
5. **Short bonds against long leases create refi risk**, worse when a subsidy or backstop does not follow the refinancing (TeraWulf: notes due 2031 against 20-year leases).
6. **Modified gross lowers NOI margin** versus NNN: compare yields only like for like.
7. **Support has a price** (reported at about US$656m for Google's support in the TeraWulf deal), paid in cash or warrants and often passed through rent.
Detailed mechanics from private bank notes are not stored here; see the deal card held by the user.
