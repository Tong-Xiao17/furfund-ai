# FurFund AI — Personalised Digital Fundraising and Adoption Matching for Animal Shelters

**Live demo:** https://tong-xiao17.github.io/furfund-ai/
**Code:** https://github.com/Tong-Xiao17/furfund-ai
**Notebook:** https://www.kaggle.com/code/rosanaaa/furfund-ai-petfinder-real-data-validation
**Video:** (3-minute walkthrough, link to be added before submission)

## The problem

Small shelters and independent rescuers live on irregular donations. Every
visitor to a campaign page sees the same generic ask — the same amount,
the same text — whether they are a first-time visitor on a phone or a
returning donor who adopted last year. Generic asks convert poorly, and
shelters have no staff to run experiments. Meanwhile, 49.7% of historical
PetFinder.my listings in our validation data were not adopted within
30 days. Those long-stay animals are exactly the ones
fundraising should target first — but a generic ask cannot tell who they
are. Potential adopters face the mirror problem: long lists of animals
with no guidance on which one fits their home, schedule, experience, or
allergies, which leads to mismatches and returns.

FurFund AI is a purely digital system with two connected engines: a
fundraising engine that personalises the ask and targets long-stay
animals, and an adoption-matching engine that ranks animals for a
specific adopter with explainable reasons. No merchandise, no logistics,
no scraping: we never query the live PetFinder.my site, app, or API, and
the demo uses fictional animals.

## Product

The product opens with the real-data model: enter an animal's listing
details and the long-stay risk model (validated below) returns its risk
of waiting, the main reasons, and its fundraising priority; campaigns
are ordered by that risk, highest first. Suggested amounts and copy
variants come from a clearly labelled synthetic-data prototype that
scores urgency, medical need, story and photo quality, social proof,
donor affinity, channel, timing, and senior status, choosing the ask
with the highest expected value (predicted conversion × amount) from a
capped RM10–120 set. A donor-type selector (first-time visitor vs
returning donor) changes the suggested amount under an assumed
price-sensitivity structure — first-time visitors assumed more sensitive
to high asks, returning donors less — while campaign order remains
long-stay risk only. That structure is a synthetic-data assumption for
the pilot A/B test to check, not a measured donor effect. Planned for production, not yet built: an
urgent-case override, a reserved impression share for hard-to-place
animals, verified shelter/rescuer accounts, rate limits, and bot
checks. Checkout is simulated, with fees disclosed before any real
payment; production payments would run through a licensed provider,
settle only to verified accounts, and keep an audit log and refund
process (also planned). Donors pay; shelters pay nothing until value
is proven, after which a planned subscription or disclosed percentage
fee sustains the platform.

The matching engine — also a clearly labelled synthetic-data prototype
with a fictional catalog — asks about housing, activity, experience,
allergies, and hours alone. Hard constraints exclude unsuitable animals
first, with reasons; the rest are ranked by a learned match score with
the main reasons shown for each animal. Combining the ranking
with the animal-side adoptability prior validated below, and feeding
successful matches back into fundraising, are planned, not yet built.

## Data science and validation

We validate on real data, with honest scope. Two legal sources, no live
scraping: (1) the Kaggle-hosted historical PetFinder.my Adoption
Prediction starter dataset mounted by this competition (14,993 labelled
profiles; rule B.6 explicitly permits historical PetFinder.my datasets
hosted on Kaggle); (2) City of Austin Animal Center intakes and
outcomes, public open data (42,196 matched dog/cat records).

**Long-stay risk (fundraising targeting).** Predicting
AdoptionSpeed ≥ 3 (not adopted within 30 days; base rate 49.7%)
from listing-time features — age, fee, photo/video count, description
length, vaccination/sterilisation/health, size, breed and colour
groups — an ensemble of L2 logistic regression and gradient boosting
reaches 5-fold cross-validated AUC **0.678** (folds 0.668–0.684), log
loss 0.646 versus 0.693 for the prevalence baseline, Brier 0.227, and
top-decile lift 1.61; a rule baseline (older + fewer photos) reaches
only 0.572. The deployed product model is the interpretable logistic
component of that family (listing features plus breed/colour groups),
exported as JSON weights and scoring new animals in the demo, at
5-fold AUC **0.670** — we report both numbers rather than
claiming the ensemble score for the shipped model. Subgroup AUCs are consistent: dogs 0.681,
cats 0.668, seniors 0.690, black-coated animals 0.669 — the model does
not collapse on the hard-to-place groups it is meant to help, though
young animals (≤6 months, AUC 0.649) remain hardest to rank.

**Adoption outcome (matching prior).** Predicting adoption versus other
outcomes from Austin intake features — age, species, sex/altered status,
intake type and condition, breed group, colour, season — the same
ensemble reaches AUC **0.776** (folds 0.767–0.783), log loss 0.556
versus 0.671 baseline, top-decile lift 1.49. Predicted-probability
quintiles separate real outcomes cleanly: adoption rate rises from
21.1% in the lowest quintile to 89.2% in the highest. Cats (0.811)
are more predictable than dogs (0.737); seniors (0.731) and
black-coated animals (0.773) remain rankable.

**What this does not prove.** No public donor-level dataset exists, so
donor conversion personalisation is still validated only on clearly
labelled synthetic sessions (AUC 0.724, log loss 0.454 vs 0.508 for the
prevalence baseline, pipeline check only). The suggested amounts are a
demonstration on that synthetic data: they vary by donor type because
the generator assumes first-time visitors are more price-sensitive than
returning donors, so the variation shows the mechanism works, not that
real donors behave this way. And
adopter–animal compatibility needs adopter outcome data we do not have.
Production training would use consented first-party campaign outcomes
from pilot shelters, recalibrated on a schedule, monitored for drift,
and — critically — validated with randomised A/B tests against the
generic-ask control before any claim of lift. Fairness monitoring
watches the known failure mode of fundraising models: favouring young,
photogenic animals over seniors and medical cases.

## Impact, cost, and viability

The success metric is incremental net funds per 1,000 visitors after
all fees, measured by A/B test, not model AUC. Even a small conversion
gain matters at shelter scale: a campaign page with 10,000 monthly
visitors converting at 2% with a US$25 average gift raises US$5,000;
a 10% relative lift is US$500 a month, without asking any donor for more
than they were
willing to give. The models are tiny CPU models (logistic regression
plus shallow boosting, exported as JSON): hosting and inference are
estimated under **US$5 per 1,000 active users per month**, excluding
payment processing fees. The arithmetic (AWS list prices, checked
2026-12-25; 4 visits/user/month, 3 inference calls/visit = 12,000
requests): API Gateway 12,000×US$1.00/1M = US$0.012, Lambda requests
US$0.002, Lambda compute 12,000×0.1s×0.25GB×US$0.0000167/GB-s =
US$0.005, transfer and logs ≈ US$0.013 — about **US$0.03 variable
cost**, or ≈US$1.03 including domain amortisation, per 1,000 users.
US$5 is a conservative ceiling, so margins stay healthy even for
small shelters (full model: `docs/cost-model.md`).

## Pilot plan: validating what public data cannot

**No pilot shelter has been recruited yet** — this is a plan, not a
partnership. We will recruit 3–5 small-to-mid shelters/rescuer networks
(20–200 animals, online campaigns, ≥5,000 pooled campaign visitors per
month) via warm introductions, direct outreach with a one-page brief,
and a public call on the demo page. Pilots get free use, weekly plain-
language reports, full data export, and 7-day exit; we ask for consent
to A/B test asks and match rankings plus aggregated outcome data under
a written data-sharing agreement. Donors/adopters can opt out of
personalisation; we collect session features and aggregated outcomes
only, never payment details, and never scrape any platform.

Two pre-registered randomised tests (α = 0.05, power 0.80): (1)
personalised vs generic ask — primary metric incremental net funds per
1,000 visitors after fees, with a fairness guardrail that the share to
senior/medical/long-stay animals must not fall. Honest power: at 2%
baseline conversion, a 10% relative lift needs ≈80,600 sessions/arm,
so the pilot pools shelters over ~8 weeks and is powered for large
effects; wide confidence intervals will be reported as such, not spun.
(2) ranked matches with reasons vs default order — primary metrics
inquiry-to-meet rate (≈1,770 profiles/arm to detect 10% → 13%) and
30/90-day return rate as a longer-horizon safety metric. Scale only if
net funds improve with CI excluding zero and fairness holds; stop if
treatment cuts funds, raises returns, or shifts money from
hard-to-place animals. Full plan: `docs/pilot-recruitment-plan.md` in
the repo.

## Limitations and next steps

This is a prototype. Real-data validation covers long-stay targeting
and animal-side adoptability, not donor conversion or adopter
compatibility; cold-start shelters have no history to personalise from;
identity verification and payment compliance must be solved with a
licensed provider before real money moves; and matching quality depends
on shelters keeping animal profiles accurate. Next steps, in order:
(1) recruit pilot shelters per the plan above; (2) run the A/B tests,
including whether the assumed donor-type price sensitivity holds;
(3) add calibration, drift, and fairness monitoring before scaling. FurFund
AI's bet is simple: shelters do not need louder asks — they need the
right ask, to the right person, for the right animal.
