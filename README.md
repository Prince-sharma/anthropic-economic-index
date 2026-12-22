# How India uses Claude

[Read the interactive report](https://prince-sharma.github.io/anthropic-economic-index/) or open index.html offline.

Independent analysis of [Anthropic Economic Index](https://huggingface.co/datasets/Anthropic/EconomicIndex), release 2026-10 v1.0. Coverage is April 2024 through October 2026. Only claude_ai.csv provides Indian geography. Claude Code and first-party API files are global only.

## Rebuild

Extract the release into release-2026-10/ beside build.py and run `python3 build.py` with Python 3.9 or later. No dependencies. The script embeds aggregates in template.html to produce index.html. The narrative and comparisons are written for this specific release. Raw files are excluded.

## Reading the figures

Each monthly point is a published share. Country rank orders October country usage_pct values. Regional concentration adds Maharashtra, Karnataka and Tamil Nadu shares. Topic profiles use request level 2 conditional metrics. Search uses one hierarchy level per view. Percentage-point gaps subtract global from India. The global sample includes India. Missing cells are not zero. See the report for sampling changes and limitations.
