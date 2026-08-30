# Diamond Hand

Turn investment transcripts and research notes into price-aware decisions with explicit valuation ranges, entry levels, risks, and thesis invalidation triggers.

## Chinese name options

- 從論點到價格
- 投資論點定價器
- 價格先行研究顧問

## Included

This repository contains only the files required to run the `price-linked-investment-advisor` Skill:

- `SKILL.md`
- `agents/openai.yaml`
- `references/`
- `scripts/validate_output.py`

Research data, transcripts, downloader code, logs, caches, and credentials are intentionally excluded.

## Use

Install or copy this directory as a Skill named `price-linked-investment-advisor`. Validate a machine-readable result with:

```text
python scripts/validate_output.py output.json
```
