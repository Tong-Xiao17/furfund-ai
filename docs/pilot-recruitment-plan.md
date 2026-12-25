# FurFund AI — Pilot Shelter Recruitment and A/B Test Plan

**Status (honest): no pilot shelter has been recruited yet.** This plan
describes how we will recruit pilot partners and validate the two claims
that public data cannot prove — donor-conversion personalisation and
adopter–animal compatibility. Nothing here is a signed partnership, a
letter of intent, or live first-party data. Until a pilot runs, all
conversion and compatibility numbers in this project remain synthetic
pipeline checks, clearly labelled as such.

## 1. Who we recruit

Target: **3–5 small-to-mid shelters or independent rescuer networks**
that (a) already run online campaign pages or social fundraising,
(b) list adoptable animals online, and (c) can share consented,
aggregated outcome data. Preferred profile:

- 20–200 animals in care; at least ~5,000 campaign-page visitors/month
  combined across pilots (needed for the sample sizes in §3).
- One named staff contact who can approve copy, confirm animal-profile
  accuracy, and review weekly results (≤1 hour/week burden).
- Existing licensed payment provider or willingness to use one;
  FurFund AI never holds donor funds directly.
- Mix of profiles if possible: one urban shelter, one rural/rescuer
  network, one senior/medical-heavy rescue — so fairness monitoring
  covers the hard-to-place groups the long-stay model targets.

Exclusions: organisations that cannot verify identity/registration,
anyone asking us to scrape PetFinder.my or other platforms, and
campaigns for animals not in the organisation's care.

## 2. Recruitment channels and offer

- **Warm introductions first:** competition community, local animal-
  welfare associations, veterinary-school and shelter-medicine networks,
  and rescuer groups the team already belongs to.
- **Direct outreach:** a one-page brief (problem, what the pilot
  measures, data we need, what the shelter gets, exit terms) sent to
  shelter managers; follow-up once, no spam sequences.
- **Public call:** a short post on the project repo/demo page inviting
  shelters to apply, with the eligibility checklist above.

The offer to pilots: free use during the pilot, weekly results report
in plain language, full export of their own data at any time, and the
right to stop with 7 days' notice. We ask for: permission to A/B test
ask amount/copy on campaign pages, permission to show match rankings
to adopters, and consented outcome data (donations aggregated per
campaign; adoption inquiry/meet/return outcomes per animal). No fee,
no exclusivity, no obligation to continue after the pilot.

Timeline: weeks 1–2 outreach and eligibility calls; week 3 consent,
data-sharing agreement, and instrumentation; weeks 4–11 the A/B tests
below; week 12 readout and go/no-go decision with each shelter.

## 3. A/B test design

Randomisation unit: visitor session (donation) / adopter profile
(matching), stratified by shelter and device. Pre-registered primary
metrics, guardrails, and stopping rules before launch; no peeking-based
stopping. Analysis: intention-to-treat, two-sided α = 0.05, power 0.80.

### 3a. Donation conversion

- **Control:** current generic ask (fixed amount, standard copy).
- **Treatment:** personalised ask amount + copy variant chosen by the
  fundraising engine, with the same guardrails as the demo (ask caps,
  urgent-case override, reserved impressions for hard-to-place
  animals, fee disclosure before checkout).
- **Primary metric:** incremental net funds per 1,000 visitors after
  all fees. Secondary: conversion rate, average gift, refund/chargeback
  rate, share of funds to senior/medical/long-stay animals (fairness
  guardrail — treatment must not reduce it).
- **Sample size (honest arithmetic):** at a 2% baseline conversion,
  detecting a 10% relative lift (2.0% → 2.2%) needs ≈ **80,600
  sessions per arm** — more than small shelters get in a quarter.
  Detecting a 20% relative lift needs ≈ 21,100 per arm; at a 3%
  baseline, a 15% lift needs ≈ 24,200 per arm. So the pilot is powered
  for *large* effects only, pooled across shelters with shelter as a
  random effect, over ~8 weeks. If pooled traffic falls short, we
  report confidence intervals, not a forced verdict, and extend or add
  shelters before claiming lift.

### 3b. Matching compatibility

- **Control:** animals shown in the shelter's default order (e.g.
  newest first), no ranking.
- **Treatment:** ranked matches with hard-constraint exclusions and
  per-animal reasons, as in the demo.
- **Primary metrics:** inquiry-to-meet rate and 30/90-day return rate.
  Secondary: time-to-adoption for long-stay animals, adopter-reported
  fit at 30 days, share of inquiries to senior/medical animals.
- **Sample size:** raising inquiry-to-meet from 10% → 13% needs
  ≈ 1,770 adopter profiles per arm; cutting returns from 12% → 9%
  needs ≈ 1,640 completed adoptions per arm — the return-rate endpoint
  will take longer than one pilot cycle, so the first readout uses
  inquiry-to-meet and 30-day fit, with returns tracked as a
  longer-horizon safety metric.

## 4. Ethics, consent, and data protection

- Written data-sharing agreement per shelter before any data flows;
  donors and adopters see a plain-language notice and can opt out of
  personalisation (they then get the control experience).
- Data minimisation: session features and aggregated outcomes only; no
  donor payment details (handled by the licensed provider), no
  adopter identity documents, no scraping of any platform.
- Animals are never deprioritised below the reserved-impression floor;
  urgent medical cases keep the override in both arms.
- Results — including null or negative results — are reported back to
  pilot shelters in full, and any public claim of lift must cite the
  pre-registered primary metric and its confidence interval.

## 5. Success thresholds and stop rules

- **Proceed to scale** if pooled net funds/1,000 visitors improve with
  a 95% CI excluding zero, the fairness guardrail holds, and
  inquiry-to-meet improves or is non-inferior with better 30-day fit.
- **Iterate** if effects are positive but CIs are wide (extend pilot,
  add shelters) or if one engine works and the other does not (ship
  the working engine only).
- **Stop** if treatment reduces net funds, increases returns, or
  shifts funds away from hard-to-place animals — regardless of AUC.

## 6. What we can say today

Validated on real public data: long-stay targeting (ensemble AUC 0.678, 14,993 Kaggle-hosted
historical PetFinder.my listings; deployed logistic model in
ml/longstay_model.json) and animal-side adoptability
(AUC 0.773, 42,196 Austin Animal Center records). **Not yet validated:**
donor-conversion lift and adopter compatibility. This plan is the
route to validate them; it is not evidence that they already work.
