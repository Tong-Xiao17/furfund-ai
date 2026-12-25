> **Superseded (2026-12-25):** this v1 draft is kept for history only. The current text is `docs/writeup-final.md` (synthetic AUC 0.724, donor-type selector). Numbers and wording below are outdated; do not submit this draft.

# FurFund AI — Personalised Digital Fundraising and Adoption Matching for Animal Shelters

*Writeup draft v1, 2026-12-24. Target ≤1,500 words. All metrics below are
from clearly labelled synthetic prototype data; they validate the pipeline,
not real-world fundraising lift.*

## The problem

Small shelters and independent rescuers live on irregular donations. Every
visitor to a campaign page sees the same generic ask — the same amount, the
same text — whether they are a first-time visitor on a phone or a returning
donor who adopted last year. Generic asks convert poorly, and shelters have
no staff to run experiments. At the same time, potential adopters face the
mirror problem: long lists of animals with no guidance on which one fits
their home, schedule, experience, or allergies, which leads to mismatches
and returns.

FurFund AI is a purely digital system with two connected engines: a
fundraising engine that personalises the ask, and an adoption-matching
engine that ranks animals for a specific adopter with explainable reasons.
No merchandise, no logistics, no scraping: the prototype uses fictional
demo animals and synthetic sessions only.

## Product

A visitor opens a campaign page for a shelter need — food, rescue, or
veterinary care. Before showing the ask, the fundraising model scores the
session from campaign and context features: urgency, medical need, story
and photo quality, social proof, donor affinity, channel, timing, and
whether the animal is a senior. The system then chooses the suggested
amount and copy variant with the highest expected value (predicted
conversion probability × amount), subject to guardrails: ask caps, an
urgent-case override so critical cases are never under-asked, and full
disclosure of platform and payment fees before donating. Checkout in the
prototype is simulated; in production, payments would run through a
licensed payment provider and settle only to verified shelter or rescuer
accounts, with an audit log and a refund/chargeback process.

The matching engine asks adopters about housing type, activity level,
experience, allergies, and hours the animal would be alone. Hard constraints
exclude unsuitable animals first — for example, an adopter with a cat
allergy never sees cats, and a dog with separation anxiety is excluded for
someone away ten hours a day. Remaining animals are ranked by a learned
match score, and every recommendation shows its reasons ("energy level fits
your activity", "good with first-time owners") and every exclusion shows
why, so the adopter can trust and correct the result. A good match also
feeds the fundraising engine: adopters and their networks are the warmest
future donors.

## Data and model

The prototype deliberately uses no PetFinder.my data, listings, or scraping.
Both models are logistic regression with interaction terms, trained on
fixed-seed synthetic data generated in the open notebook, so anyone can
reproduce every number. The fundraising model uses 6,000 synthetic
sessions (80/20 holdout): AUC 0.7276 against a 0.5 baseline, log loss
0.5945, Brier score 0.2033, and top-decile lift 1.99 — meaning the
sessions the model ranks highest convert at about twice the base rate in
the synthetic world. The matching model uses 8,000 synthetic
adopter–animal pairs: AUC 0.6211, log loss 0.6683, Brier 0.2378,
top-decile lift 1.327. These figures prove the end-to-end pipeline —
feature engineering, training, calibration checks, expected-value ask
selection, explainable ranking, and API serving — works and is
reproducible. They do not prove real donors will behave this way.

Production training would replace synthetic data with consented first-party
campaign outcomes from partner shelters: impressions, asks shown, amounts,
and completed donations, plus adoption outcomes and returns for the matcher.
Models would be recalibrated on a schedule, monitored for drift, and —
critically — validated with randomised A/B tests against the generic-ask
control before any claim of lift. Fairness checks would watch for the known
failure mode of fundraising models: favouring young, photogenic animals
over seniors and medical cases. The urgent-case override and a reserved
share of impressions for hard-to-place animals are designed against that.

## Impact and viability

The success metric is incremental net funds per 1,000 visitors after all
fees, measured by A/B test, not model AUC. Even a small conversion gain
matters at shelter scale: a campaign page with 10,000 monthly visitors
converting at 2% with a US$25 average gift raises US$5,000; a 10% relative
lift is US$500 a month — roughly a month of food for a small shelter —
without asking any donor for more than they were willing to give. Donors
pay; shelters pay nothing until value is proven, after which an optional
subscription or a disclosed percentage fee can sustain the platform. The
models are tiny CPU logistic regressions: hosting and inference are
estimated under US$5 per 1,000 active users per month, excluding payment
processing fees, so margins stay healthy even for small shelters.

## Limitations and next steps

This is a prototype. Synthetic metrics cannot establish causality or real
conversion lift; cold-start shelters have no history to personalise from;
identity verification and payment compliance must be solved with a licensed
provider before real money moves; and matching quality depends on shelters
keeping animal profiles accurate. Next steps, in order: (1) publish the
reproducible notebook and live demo; (2) recruit pilot shelters for
consented data collection; (3) run the first A/B test of personalised vs
generic asks; (4) add calibration, drift, and fairness monitoring before
scaling. FurFund AI's bet is simple: shelters do not need louder asks, they
need the right ask, to the right person, for the right animal.
