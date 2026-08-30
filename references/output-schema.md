# Price-linked investment output schema

Keep the schema as plain JSON so it can be inspected, diffed, and rerun without a database.

```json
{
  "security": {"ticker": "ABC", "name": "...", "market": "US", "currency": "USD", "business_type": "...", "lifecycle_stage": "pre_revenue|hypergrowth|mature|cyclical|turnaround|financial|asset_heavy|conglomerate|reit"},
  "as_of": "2026-08-30T12:00:00+08:00",
  "thesis_status": "investment_thesis_found|no_investment_thesis_found|insufficient_evidence",
  "source_view": {"summary": "...", "claim_ids": ["c-001"]},
  "claims": [
    {
      "claim_id": "c-001",
      "source": "video|external",
      "location": "00:12:08",
      "text": "原子化主張",
      "type": "fact|assumption|forecast|opinion|recommendation|risk",
      "target": "ABC",
      "metric": "revenue|margin|price|rate|other",
      "value": null,
      "unit": null,
      "period": null,
      "condition": null,
      "verification": "verified|unverified|contradicted|not_applicable",
      "confidence": "high|medium|low"
    }
  ],
  "argument_chain": {
    "observations": [{"text": "...", "claim_ids": ["c-001"]}],
    "mechanisms": [{"text": "...", "claim_ids": ["c-002"]}],
    "financial_impact": [{"text": "...", "claim_ids": ["c-003"]}],
    "catalysts": [{"text": "...", "claim_ids": ["c-004"]}],
    "valuation_implication": [{"text": "...", "claim_ids": ["c-005"]}]
  },
  "valuation_and_price_map": {
    "method": "dcf|fcfe|normalized_multiple|ev_ebitda|ev_sales|pb_roe|sotp|nav|comparables|other",
    "method_selection_reason": "...",
    "model_mix": {"primary": "dcf", "cross_check": "ev_sales", "cross_check_role": "not_used|sanity_check|range_challenge", "why_this_mix": "...", "divergence_note": "..."},
    "formula": "...",
    "assumptions": [
      {"name": "normalized_eps", "value": null, "unit": "currency/share", "period": "FY2027E", "source_claim_ids": [], "basis": "reported|estimated|analyst_derived"}
    ],
    "scenarios": {
      "bear": {"drivers": [], "fair_value": null},
      "base": {"drivers": [], "fair_value": null},
      "bull": {"drivers": [], "fair_value": null}
    },
    "current_price": {"value": null, "currency": "USD", "source": "...", "retrieved_at": "..."},
    "fair_value": {"bear": null, "base": null, "bull": null},
    "margin_of_safety": null,
    "buy_below": null,
    "review_or_trim_above": null,
    "expected_return_to_base": null,
    "annualized_return_to_base": null,
    "time_horizon": "..."
  },
  "target_price_challenge": {
    "input_target": {"value": null, "currency": "USD", "target_date": null, "source": null},
    "search_protocol": {"required_assumptions": [], "disconfirming_queries": [], "supporting_queries": [], "source_priority": ["primary", "audited_or_regulatory", "reputable_reporting", "secondary_commentary"]},
    "implied_requirements": [
      {"variable": "required_eps", "value": null, "unit": "currency/share", "period": "FY2027E", "formula": "target price / target P-E", "status": "verified|unverified|contradicted"}
    ],
    "attack_points": [
      {"category": "valuation|business|industry|news_and_catalysts|management_capability|macro_regulatory", "claim": "...", "source": "...", "as_of": "...", "affected_variable": "...", "direction": "down|up|unclear", "materiality": "high|medium|low", "verification": "verified|unverified|contradicted|noise", "estimated_value_impact": null}
    ],
    "noise_rejected": [{"item": "...", "reason": "..."}],
    "management_capability_review": [{"dimension": "guidance|execution|capital_allocation|governance|incentives|succession", "evidence": "...", "source": "...", "assessment": "supports|attacks|unclear"}],
    "verdict": "not_provided|survives|haircut|rejected|not_testable",
    "changes_to_assumptions": []
  },
  "recommendation": {
    "action": "accumulate|buy|hold|watch|reduce|avoid",
    "price_condition": "...",
    "confidence": "high|medium|low"
  },
  "risks_and_invalidation": [],
  "verified_facts": [],
  "unknowns_and_conflicts": [],
  "evidence_index": [],
  "quality_notes": []
}
```
