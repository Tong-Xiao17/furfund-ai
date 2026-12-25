> **已被取代（2026-12-25）：** 本大綱為歷史文件，現行定稿見 `docs/writeup-final.md`；下方說法（含 personalises the ask）未含第 8 輪捐款者類型與合成假設說明，不要照此提交。

# FurFund AI — Writeup 草稿大綱（目標 ≤1,500 英文字）

## Title / hook（100 字）
Small shelters lose donations when every visitor sees the same generic ask. FurFund AI personalises the ask amount and message while keeping payments transparent.

## Problem and users（200 字）
- Shelters/rescuers need steady food, rescue and vet-care funding.
- Donors need trust, urgency and a suitable amount.
- Purely digital fundraising; no merchandise or logistics.

## Product（300 字）
- Campaign page with fictional demo data in prototype.
- ML recommends ask amount and copy variant.
- Simulated checkout in demo; production uses a licensed payment provider sandbox/live account, funds settle to verified shelter/rescuer accounts.
- Who pays: donors; optional shelter subscription only after value is proven. Platform fee and payment fee disclosed before donation.

## Data and model（350 字）
- Current prototype: clearly labelled synthetic sessions, no PetFinder.my scraping/listings.
- Features: urgency, medical need, story/photo quality, social proof, donor affinity, ask, channel, timing, senior animal.
- Logistic regression with interactions; expected-value ask optimisation.
- Holdout metrics from notebook; explicitly state synthetic metrics are pipeline validation, not real lift.
- Production: consented first-party campaign outcomes, calibration, A/B test, fairness and drift monitoring.

## Impact and viability（250 字）
- Success metric: incremental net funds per 1,000 visitors after fees.
- Guardrails: ask caps, urgent-case override, verified recipients, refund/chargeback process, audit log.

## Cost and margin（150 字）
- Tiny CPU model; estimate hosting/inference under US$5 per 1,000 active users/month, excluding payment fees.
- Compare with expected funds raised under conservative conversion scenarios; validate with host quotes.

## Limitations（150 字）
- Synthetic data, no causal claim yet, identity/payment compliance, cold start, bias toward photogenic animals.

## Attachments checklist
- Public Kaggle Notebook
- Live demo link kept online through judging
- Public GitHub repo if code is outside notebook
- Cover image, screenshots, ≤3-minute YouTube video
