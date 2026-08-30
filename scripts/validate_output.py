"""Small contract check for price-linked investment outputs."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


ACTIONS = {"accumulate", "buy", "hold", "watch", "reduce", "avoid"}
METHODS = {"dcf", "fcfe", "normalized_multiple", "ev_ebitda", "ev_sales", "pb_roe", "sotp", "nav", "comparables", "other"}
CHALLENGE_VERDICTS = {"not_provided", "survives", "haircut", "rejected", "not_testable"}
STAGES = {"pre_revenue", "hypergrowth", "mature", "cyclical", "turnaround", "financial", "asset_heavy", "conglomerate", "reit"}


def number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate(data: dict) -> list[str]:
    errors = []
    for key in ("security", "as_of", "thesis_status", "valuation_and_price_map", "recommendation"):
        if key not in data:
            errors.append(f"missing top-level field: {key}")

    security = data.get("security") or {}
    valuation = data.get("valuation_and_price_map") or {}
    current = valuation.get("current_price") or {}
    fair = valuation.get("fair_value") or {}
    recommendation = data.get("recommendation") or {}
    challenge = data.get("target_price_challenge")

    if data.get("thesis_status") == "investment_thesis_found":
        if not security.get("ticker"):
            errors.append("investment thesis requires security.ticker")
        if security.get("lifecycle_stage") not in STAGES:
            errors.append("investment thesis requires a valid security.lifecycle_stage")
        for key in ("value", "currency", "source", "retrieved_at"):
            if not current.get(key):
                errors.append(f"current price requires {key}")
        if not number(current.get("value")):
            errors.append("current_price.value must be numeric")
        values = [fair.get(key) for key in ("bear", "base", "bull")]
        if not all(number(value) for value in values):
            errors.append("fair_value.bear/base/bull must be numeric")
        elif not values[0] <= values[1] <= values[2]:
            errors.append("fair value must satisfy bear <= base <= bull")
        if valuation.get("method") not in METHODS:
            errors.append("valuation.method is invalid")
        if not valuation.get("method_selection_reason"):
            errors.append("valuation requires method_selection_reason")
        if not valuation.get("formula"):
            errors.append("valuation requires formula")
        if not isinstance(valuation.get("assumptions"), list) or not valuation.get("assumptions"):
            errors.append("valuation requires non-empty assumptions")
        model_mix = valuation.get("model_mix")
        if not isinstance(model_mix, dict):
            errors.append("valuation requires model_mix")
        elif model_mix.get("primary") != valuation.get("method"):
            errors.append("model_mix.primary must match valuation.method")
        elif model_mix.get("cross_check_role") not in {"not_used", "sanity_check", "range_challenge"}:
            errors.append("model_mix.cross_check_role is invalid")
        if not number(valuation.get("margin_of_safety")) or not 0 < valuation["margin_of_safety"] < 1:
            errors.append("margin_of_safety must be between 0 and 1")
        if not number(valuation.get("buy_below")) or valuation["buy_below"] <= 0:
            errors.append("valuation.buy_below must be positive numeric")
        elif all(number(value) for value in values) and number(valuation.get("margin_of_safety")):
            expected_buy_below = values[1] * (1 - valuation["margin_of_safety"])
            if not math.isclose(valuation["buy_below"], expected_buy_below, rel_tol=0.02, abs_tol=0.01):
                errors.append("buy_below must equal base fair value * (1 - margin_of_safety)")
        expected_return = valuation.get("expected_return_to_base")
        if expected_return is not None and number(current.get("value")) and number(fair.get("base")):
            calculated_return = fair["base"] / current["value"] - 1
            if not math.isclose(expected_return, calculated_return, rel_tol=0.02, abs_tol=0.01):
                errors.append("expected_return_to_base does not match base/current - 1")
        for key in ("method", "buy_below", "time_horizon"):
            if valuation.get(key) in (None, ""):
                errors.append(f"valuation requires {key}")
        if not recommendation.get("price_condition"):
            errors.append("recommendation requires price_condition")
        if recommendation.get("action") not in ACTIONS:
            errors.append("recommendation.action is invalid")
    elif recommendation.get("action") in {"buy", "accumulate", "reduce"}:
        errors.append("actionable action requires investment_thesis_found")

    if challenge is not None:
        if not isinstance(challenge, dict):
            errors.append("target_price_challenge must be an object")
        else:
            verdict = challenge.get("verdict")
            if verdict not in CHALLENGE_VERDICTS:
                errors.append("target_price_challenge.verdict is invalid")
            if verdict and verdict != "not_provided":
                if not isinstance(challenge.get("search_protocol"), dict):
                    errors.append("target_price_challenge requires search_protocol")
                for key in ("implied_requirements", "attack_points", "noise_rejected", "management_capability_review"):
                    if not isinstance(challenge.get(key), list):
                        errors.append(f"target_price_challenge requires list: {key}")
                if not challenge.get("attack_points"):
                    errors.append("target_price_challenge requires at least one attack point")

    return errors


def self_test() -> None:
    sample = {
        "security": {"ticker": "TEST", "lifecycle_stage": "mature"},
        "as_of": "2026-08-30T00:00:00Z",
        "thesis_status": "investment_thesis_found",
        "valuation_and_price_map": {
            "method": "normalized_multiple",
            "method_selection_reason": "stable profitable business",
            "model_mix": {"primary": "normalized_multiple", "cross_check": "dcf", "cross_check_role": "sanity_check"},
            "formula": "normalized EPS * target P/E",
            "assumptions": [{"name": "normalized_eps", "value": 5, "basis": "estimated"}],
            "current_price": {"value": 80, "currency": "USD", "source": "test", "retrieved_at": "2026-08-30T00:00:00Z"},
            "fair_value": {"bear": 70, "base": 100, "bull": 130},
            "margin_of_safety": 0.25,
            "buy_below": 75,
            "time_horizon": "3 years",
        },
        "target_price_challenge": {
            "implied_requirements": [{"variable": "required_eps", "value": 5}],
            "search_protocol": {"required_assumptions": [], "disconfirming_queries": [], "supporting_queries": [], "source_priority": ["primary"]},
            "attack_points": [{"category": "valuation", "claim": "peer multiple may compress", "verification": "unverified"}],
            "noise_rejected": [],
            "management_capability_review": [{"dimension": "execution", "assessment": "unclear"}],
            "verdict": "survives",
        },
        "recommendation": {"action": "watch", "price_condition": "buy below 75"},
    }
    assert validate(sample) == []
    sample["valuation_and_price_map"]["fair_value"]["bull"] = 60
    assert validate(sample)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path, nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("self-test: ok")
        return 0
    if not args.path:
        parser.error("path is required unless --self-test is used")
    data = json.loads(args.path.read_text(encoding="utf-8"))
    errors = validate(data)
    print(json.dumps({"valid": not errors, "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
