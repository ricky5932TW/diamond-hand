# Valuation methods: when to use them and how to attack them

Use one primary method and, at most, one cross-check. The numbers below are synthetic examples to show the mechanics; they are not investment advice.

## Company stage and model-selection matrix

First classify the business. “Stage” means the economics of the company, not its age or the date of the video.

| Stage / type | What is usually observable | Primary model | Cross-check and model count | What not to do |
| --- | --- | --- | --- | --- |
| Pre-revenue startup | Milestones, users, contracts, cash runway; no stable earnings | Scenario or milestone value; use EV/Sales only if a credible revenue path exists | Probability-weighted bear/base/bull plus one dilution/runway check; 0–1 price models if inputs are weak | Do not use a precise terminal-value DCF or mature-company P/E. Often return `not_testable`. |
| Hypergrowth software/platform | Rapid revenue growth, retention, gross margin, cash burn, reinvestment | DCF/FCFE with explicit deceleration | EV/Sales or EV/Gross-Profit cross-check; 2 models are normally required | Do not extrapolate peak growth forever or use sales multiples without a margin path. |
| Mature profitable company | Stable earnings, FCF, payout, competitive position | Normalized P/E or P/FCF | DCF or historical/peer multiple sanity check; 1 primary + 1 light check | Do not use one unusually strong quarter or an unadjusted peak multiple. |
| Cyclical / semiconductor / commodity | Mid-cycle margins, utilization, inventory, capex and pricing cycle | Mid-cycle normalized P/E or EV/EBITDA | Cycle-normalized DCF/FCF; 2 models are required when earnings are near a peak/trough | Do not capitalize peak earnings or treat a spot price as sustainable. |
| Turnaround / distressed | Liquidity, debt maturities, asset sales, restructuring milestones | SOTP/NAV or recovery/liquidation value | Downside recovery plus normalized EV/EBITDA; 2 scenario models | Do not value it on management's aspirational long-run margin alone. |
| Bank / insurer | Book value, sustainable ROE, capital and credit quality | P/B–ROE or residual income | The other of P/B–ROE and residual income; 1 primary + 1 check | Do not use EV/EBITDA or book value as an unconditional floor. |
| Asset-heavy / resource / property | Reserves, replacement cost, asset values, maintenance capex | NAV/SOTP | Normalized FCF or commodity-price sensitivity; 2 models if assets are heterogeneous | Do not use stale appraisals or ignore reclamation, debt, or holding discounts. |
| Conglomerate / holding company | Separable segments, cross-holdings, capital allocation | SOTP | Public comps plus holding-company discount; 2 models are required | Do not apply one group multiple to businesses with different economics. |
| REIT / income vehicle | Occupancy, rent, FFO/AFFO, NAV, refinancing | NAV or FFO multiple | The other method as a check; 1 primary + 1 check | Do not treat accounting earnings as distributable cash flow. |

### How many models to use

- Use one primary model and one cross-check for mature, financial, and income businesses.
- Use two explicit models for hypergrowth, cyclical, turnaround, asset-heavy, and conglomerate businesses because one assumption set is fragile.
- For pre-revenue businesses, use scenario probabilities and milestones; if those cannot be evidenced, do not manufacture a price target.
- Do not average model outputs merely to hide disagreement. Use the second model to identify which assumption is wrong, then rebuild the range. If the gap remains material, label the result `insufficient_evidence` or `not_testable`.

### Stage-transition rule

Reclassify the model when economics change: pre-revenue to commercial revenue, hypergrowth to deceleration, peak-cycle to mid-cycle, turnaround to normalized operations, or a conglomerate segment becomes separable. Reusing the old model without re-underwriting the drivers is a logic failure.

### Short stage examples

- A hypergrowth SaaS company with 40% growth and negative FCF uses DCF as primary, with EV/Sales as a cross-check. If DCF requires 25% growth for ten years but EV/Sales implies a margin that has never appeared, attack the target rather than average the two values.
- A mature industrial company with normalized EPS 5 uses 18× P/E for a 90 base value, with DCF as a check. If DCF gives 72 because capex is understated in the P/E view, the base case must explain or correct that difference.
- A cyclical memory company uses mid-cycle EBITDA, not the current peak EBITDA, and cross-checks with a normalized FCF model. A target based on peak margins fails unless the transcript supplies evidence that the cycle structure has permanently changed.
- A bank with book value per share 40 and sustainable ROE below cost of equity cannot justify an automatic 1.5× P/B target. Use P/B–ROE and residual income to test whether the target should be closer to 1.0×.

## Normalized multiple

Use for a profitable company whose earnings are reasonably stable after normalizing a cycle or one-off item.

`fair value per share = normalized EPS × justified P/E`

Example: normalized EPS is 5. A bear/base/bull P/E of 15/20/25 gives fair values of 75/100/125. If the current price is 80 and the uncertainty margin is 25%, `buy_below = 100 × (1 - 0.25) = 75`; the model says watch, not buy. Attack the 100 target by checking whether EPS 5 is repeatable and whether a P/E of 20 is supported by growth, ROIC, margins, and peers.

## DCF / FCFE

Use when future cash flow can be forecast with enough visibility.

`equity value = sum(FCF_t / (1 + r)^t) + terminal value / (1 + r)^n`

Example: a target is produced with 8% annual FCF growth for five years, a 10% discount rate, and 3% terminal growth. Attack it by testing whether the company can fund the required capex, whether 8% growth exceeds the addressable market, whether margins and working capital support FCF, and whether terminal value dominates the result. Never use terminal growth equal to or above the discount rate.

## EV/EBITDA or EV/Sales

Use when earnings are temporarily distorted or negative, but the path to normalized operating profit is observable.

`equity value = enterprise value - net debt + non-operating assets`

Example: target EV is 1,000, net debt is 200, and there are 100 shares, so equity value is 800 or 8 per share. Attack the target by asking whether the EBITDA margin can actually normalize, whether debt is understated, and whether EV/Sales is hiding weak unit economics. Sales alone is never a value conclusion.

## P/B with ROE

Use mainly for banks and insurers, where book value and capital quality are meaningful.

Example: book value per share is 20 and a proposed 1.5x P/B implies 30. That multiple needs sustainable ROE above the cost of equity, adequate capital, and acceptable credit/asset quality. If ROE only matches the cost of equity or book value is impaired, attack the 1.5x assumption rather than accepting book value as a floor.

## SOTP / NAV

Use when businesses or assets have materially different economics and can be valued separately.

Example: segment values are 600 and 400, net debt is 200, and a 15% holding-company discount applies. Net asset value is `(600 + 400 - 200) × 0.85 = 680`; with 100 shares, fair value is 6.8 per share. Attack double counting, stale private-asset marks, hidden liabilities, and whether the discount reflects governance or liquidity risk.

## Cross-model attack checklist

For any model, reverse the target into the required operating result and then search for evidence that breaks that requirement. A price is not rejected because an article sounds negative; it is rejected when a verified fact changes a material input enough to move the fair-value range, or when a critical input cannot be verified.
