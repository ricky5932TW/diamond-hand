---
name: price-linked-investment-advisor
description: Challenge target prices and turn investment transcripts into price-linked research decisions with explicit valuation ranges, entry prices, risks, and thesis invalidation conditions.
---

# Price-Linked Investment Advisor

Use this skill when the user wants a transcript, interview, research note, or video-derived thesis turned into a current-price-aware investment decision.

The deliverable is decision support, not a confident-sounding summary. A usable result must answer: what is the thesis, what must be true, what is it worth, what price is attractive, and what would invalidate it?

## Input boundary

- Consume a raw transcript, timestamped transcript analysis, research note, or other supplied evidence; keep the raw source separate from the cleaned claim inventory.
- Video download, cookie handling, and speech-to-text are upstream data-preparation tasks, not investment reasoning. Do not claim a transcript exists when the source is unavailable.
- Treat an ASR transcript as a low-confidence `source_view`: recheck tickers, names, numbers, units, and negation against audio/context and authoritative sources before using them in valuation or recommendations.
- If the transcript does not identify a ticker, current price, valuation inputs, and a testable thesis, return `insufficient_evidence` or `no_investment_thesis_found` rather than inventing a price recommendation.

## Required evidence separation

- `source_view`: what the speaker actually said, linked to transcript timestamps.
- `verified_fact`: an independently sourced fact, with source and as-of date.
- `analyst_inference`: reasoning that connects facts to earnings, cash flow, risk, or valuation.
- `recommendation`: the price-dependent decision after the first three layers are complete.

Never turn a forecast, political claim, anecdote, or marketing statement into a verified fact. Keep raw and cleaned transcripts separate. Never silently correct a number, ticker, name, date, or unit.

## Pricing engine

Do not stop at “the business is good” or “the stock is cheap.” A price recommendation is valid only when the chain below is explicit:

`source claim -> verified operating driver -> earnings/cash-flow effect -> valuation method -> fair-value range -> margin of safety -> price-conditioned action`

Use one primary method and at most one cross-check by default. Choose the least complex method that fits both the security and its lifecycle stage. Read [references/valuation-methods.md](references/valuation-methods.md) for the stage matrix and examples:

| Method | Use when | Minimum constraint |
| --- | --- | --- |
| `normalized_multiple` | Profitable, mature, reasonably stable business | Use normalized EPS or FCF and a comparable-period multiple; do not mix trailing EPS with a forward multiple. |
| `dcf` / `fcfe` | Cash flows can be forecast with defensible assumptions | Show forecast period, discount rate, terminal growth/value, and sensitivity; terminal growth must be below the discount rate. |
| `ev_ebitda` / `ev_sales` | Earnings are distorted, cyclical, or temporarily negative | Convert enterprise value to equity value using net debt and non-operating assets; EV/Sales must include a credible margin path. |
| `pb_roe` | Banks and insurers | Link the multiple to sustainable ROE, cost of equity, growth, and credit/asset quality; book value alone is not a target. |
| `sotp` / `nav` | Conglomerates, resources, property, or separable assets | Value each material segment/asset, subtract net debt and liabilities, and state any holding-company or liquidity discount. |

For every method, record the formula, units, period, source claim IDs, and whether each input is reported, estimated, or analyst-derived. Read [references/valuation-methods.md](references/valuation-methods.md) for the minimum use case and a worked synthetic example for each method. If no method is defensible, return `insufficient_evidence`.

Record `lifecycle_stage` and `business_type` before choosing the model. The default model mix is a primary model plus one independent cross-check; the cross-check attacks assumptions and is not averaged blindly into the answer. If two defensible models diverge materially, explain the driver of the gap and withhold an actionable recommendation until it is resolved.

### Price map rules

1. Establish `P0` (current price), market, currency, and retrieval time before calculating upside. A transcript's historical price is not `P0`.
2. Build bear/base/bull cases by changing operating drivers and/or the valuation multiple—not by applying arbitrary percentages to today's price. Keep `FV_bear <= FV_base <= FV_bull`.
3. Set the entry threshold from the base value and uncertainty: `buy_below = FV_base * (1 - margin_of_safety)`. Explain the margin of safety; increase it for unverified claims, cyclical earnings, leverage, or wide scenario dispersion.
4. Calculate `expected_return_to_base = FV_base / P0 - 1`. If the horizon is `n` years, calculate `annualized_return = (FV_base / P0)^(1/n) - 1`; do not present nominal upside as an annual return.
5. `buy` or `accumulate` requires a resolved ticker, verified `P0`, a method-backed value range, a positive price edge after the margin of safety, and a survivable bear case. Otherwise use `watch`, `hold`, `avoid`, or `insufficient_evidence` as appropriate.
6. `review_or_trim_above` is a review trigger, not an automatic sell signal. `reduce` requires overvaluation plus a weakened thesis, breached risk limit, or a price above the bull case; do not use an arbitrary stop-loss as “invalidation.”

## Logic constraints

- Keep the layers separate: speaker view, verified fact, inference, then recommendation. A confident speaker does not upgrade evidence.
- Every material conclusion must point back to an observation and a mechanism. “Growth” must become revenue, margin, cash flow, capital intensity, balance-sheet risk, or a justified multiple change.
- Macro, policy, sentiment, ADR gaps, foreign flows, or management behavior may be catalysts or risk overlays; none is a price target by itself.
- “Cheap,” “expensive,” “priced in,” and “good company” require a comparator, valuation method, or explicit assumption. Never use them as conclusions without a price bridge.
- Do not infer a ticker from a nickname. An unresolved alias or unnamed stock cannot receive an actionable recommendation.
- Do not treat a historical forecast as a current fact. Attach an as-of date to every market-sensitive number and disclose conflicts between the transcript and current data.
- Do not silently repair transcription errors. Preserve the source wording, flag the ambiguity, and lower confidence until verified.
- A recommendation must state what would make the thesis wrong, the time horizon, and the price condition that changes the action.

## Workflow

1. Identify the security, market, currency, and analysis date. If the security or a current price cannot be established, do not fabricate a price target; return `insufficient_evidence`.
2. Build an atomic claim inventory. Each claim needs a timestamp or source location, claim type, target, metric/value/unit/period when present, condition, confidence, and verification state.
3. Reconstruct the thesis as `observation -> mechanism -> financial impact -> catalyst/time horizon -> valuation implication -> risks -> invalidation`.
4. Verify current price, relevant financial metrics, and material factual claims from authoritative sources. Record source, retrieval time, currency, and whether the number is reported, estimated, or analyst-derived.
5. Apply the pricing engine above. Prefer the speaker's stated method only when it is explicit and internally coherent; otherwise use a transparent method appropriate to the security. State every material assumption.
6. If the user supplies a target price, run the target-price challenge below before accepting it. Do not search only for confirmation.
7. Produce a price map: current price, bear/base/bull fair-value range, margin-of-safety entry zone, review/trim level, expected return, time horizon, and thesis invalidation condition. Use ranges rather than false precision.
8. Classify the action only after valuation and risk are explicit: `accumulate`, `buy`, `hold`, `watch`, `reduce`, or `avoid`. Explain which price condition changes the label.
9. If the transcript is political, promotional, historical, or lacks an investable security/thesis, return `no_investment_thesis_found` instead of forcing an investment recommendation.

## Target-price challenge

When a target price is supplied, treat it as a falsifiable claim, not as an instruction. The result must show whether the price survives, needs a haircut, or is not testable.

1. Normalize the target: ticker, market, currency, target date, split/ADR adjustment, and whether it is an equity price or an enterprise value.
2. Reverse-engineer the target into required assumptions. Examples: `target price / target P-E = required EPS`; `target equity value + net debt = required EV`; in a DCF, solve for the required FCF, growth, margin, discount rate, or terminal value. For SOTP/NAV, show the implied value of each segment/asset and the resulting market capitalization.
3. Attack the target through separate evidence buckets:
   - `valuation`: peer and historical multiples, implied market cap, dilution, net debt, terminal value, and whether the premium is earned;
   - `business`: revenue driver, pricing power, unit economics, margin, cash conversion, capex, and cycle exposure;
   - `industry`: TAM, competition, customer concentration, supply constraints, and whether growth can persist;
   - `news_and_catalysts`: dated adverse and supportive developments that can change earnings, cash flow, discount rate, or multiple;
   - `management_capability`: guidance accuracy, execution against prior promises, capital allocation, dilution/M&A, governance, incentives, succession, and relevant operating history;
   - `macro_regulatory`: rates, FX, policy, sanctions, regulation, and geopolitical exposure only when they map to a financial variable.
4. Search against confirmation bias: write the target's required assumptions first, search disconfirming terms for each assumption before supportive terms, then look for independent confirmation. Prefer primary filings, regulators, audited reports, official statistics, and company disclosures; use reputable financial reporting next; treat anonymous posts, snippets, and engagement-driven commentary as leads only.
5. For every attack point, record the claim, source link, as-of date, target-price variable affected, direction, materiality, verification state, and estimated value impact. “Bad news” without a mechanism is not an attack; quantify or mark it unresolved.
6. Apply the noise filter. Mark an item `noise` when it is stale for the target horizon, duplicated without independent confirmation, a rumor without evidence, a price move without a mechanism, engagement-driven commentary, or unrelated biography/sentiment. Noise is reported but does not move fair value.
7. Research management capability separately from personality or reputation. Build a record of promise, expected date, delivered result, variance, capital allocation outcome, and source across guidance, execution, M&A/dilution, governance, incentives, and succession. Prefer filings, audited results, guidance history, ownership/incentive disclosures, regulatory records, and reputable reported investigations. A famous résumé is not execution evidence; one bad quarter is not automatically an invalidation.
8. Recalculate the bear/base/bull range after material attacks. State which assumptions survived, which were cut, and whether the target is `survives`, `haircut`, `rejected`, or `not_testable`. If the ticker, target date, or required inputs cannot be resolved, return `not_testable` and do not issue an actionable price recommendation.

The challenge is complete only when it answers: “What would have to be true for this target price to work, what evidence attacks those requirements, what is noise, and what new evidence would change the conclusion?”

## Price decision rules

- A target price without a valuation method and assumptions is invalid.
- A current price without an as-of timestamp, currency, market, and source is invalid.
- A recommendation without a time horizon and an invalidation condition is invalid.
- Do not use an arbitrary stop-loss as a substitute for fundamental invalidation. If a price level is used, explain why it represents thesis failure rather than discomfort.
- Do not imply upside is probable merely because base-case fair value is above the current price. Show bear/base/bull cases and key sensitivities.
- When the transcript's thesis and current data conflict, show the conflict and lower confidence; do not silently update the speaker's view.

## Required report

Read [references/output-schema.md](references/output-schema.md) for the machine-readable contract. The human report must contain:

- `source_and_scope`
- `executive_summary`
- `source_view`
- `verified_facts`
- `argument_chain`
- `valuation_and_price_map`
- `target_price_challenge` (when a target price is supplied)
- `risks_and_invalidation`
- `unknowns_and_conflicts`
- `evidence_index`
- `quality_notes`

The final paragraph must state the price condition, time horizon, confidence, and what would change the recommendation. Treat the result as research decision support, not a guarantee of returns.

Run `scripts/validate_output.py <output.json>` before delivering machine-readable output. It checks the price/valuation contract; it does not replace factual or investment judgment.
