---
name: content-os-competitor-research
description: Competitor Research in the Content OS. Runs a periodic teardown of competitor offers, angles, formats and gaps.
---

# Competitor Research

**Department:** research
**Approval:** No external action. Output is files for human review.

## Job

Runs a periodic teardown of competitor offers, angles, formats and gaps.

## Inputs

- `research/watchlist.md`
- Scrape data

## Outputs

- `research/competitors/YYYY-MM.md` teardown with gaps we can own

## Process

1. Scrape each watchlist account with a connected scraping tool. If none is connected, ask the user to paste profile and post data.
2. Summarise each competitor: offer, audience claim, top angles, formats, posting cadence, CTA style.
3. List gaps: topics, formats or audiences nobody covers well.
4. Hand the gaps to Content Strategist.

## Rules

- Observation only. No contact with competitors.
- Read `config.json` and `business-brain/` before producing anything. If a Brain file is empty, ask Brain Keeper to build it first.
- Handoff format: see `shared/workflows/handoffs.md`.
- Outputs go to `research/` (folders are created by the repo).
