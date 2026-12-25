# FurFund AI — Personalised Digital Fundraising and Adoption Matching for Animal Shelters

**Live demo:** https://tong-xiao17.github.io/furfund-ai/
**Code:** https://github.com/Tong-Xiao17/furfund-ai
**Notebook:** https://www.kaggle.com/code/rosanaaa/furfund-ai-synthetic-data-demo
**Video:** (3-minute walkthrough, link to be added before submission)

## The problem

Small shelters and independent rescuers live on irregular donations. Every
visitor to a campaign page sees the same generic ask — the same amount,
the same text — whether they are a first-time visitor on a phone or a
returning donor who adopted last year. Generic asks convert poorly, and
shelters have no staff to run experiments. Meanwhile, 49.7% of historical
PetFinder.my listings in our validation data waited more than 30 days to
be adopted, or never were. Those long-stay animals are exactly the ones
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

A visitor opens a campaign page for a shelter need — food, rescue, or
veterinary care. Before showing the ask, the fundraising model scores
the session from campaign and context features: urgency, medical need,
story and photo quality, social proof, donor affinity, channel, timing,
and whether the animal is a senior. A long-stay risk model (validated
below) flags animals likely to wait, so sponsorship asks are directed
where the need is greatest. The system then chooses the suggested amount
and copy variant with the highest expected value (predicted conversion
probability × amount), subject to guardrails: ask caps, an urgent-case
override so critical cases are never under-asked, a reserved share of
impressions for hard-to-place animals, and full disclosure of platform
and payment fees before donating. Anti-abuse controls include verified
shelter/rescuer accounts only, rate limits, and bot checks before
checkout. Checkout in the prototype is simulated; in production,
payments run through a licensed payment provider and settle only to
verified shelter or rescuer accounts, with an audit log and a
refund/chargeback process. Donors pay; shelters pay nothing until value
is proven, after which an optional subscription or a disclosed
percentage fee sustains the platform.

The matching engine asks adopters about housing type, activity level,
experience, allergies, and hours the animal would be alone. Hard
constraints exclude unsuitable animals first — an adopter with a cat
allergy never sees cats, and a dog with separation anxiety is excluded
for someone away ten hours a day. Remaining animals are ranked by a
learned match score combined with an animal-side adoptability prior
(validated below), and every recommendation shows its reasons ("energy
level fits your activity", "good with first-time owners") and every
exclusion shows why, so the adopter can trust and correct the result. A
good match also feeds the fundraising engine: adopters and their
networks are the warmest future donors.

## Data science and validation

We validate on real data, with honest scope. Two legal sources, no live
scraping: (1) the Kaggle-hosted historical PetFinder.my Adoption
Prediction starter dataset mounted by this competition (14,993 labelled
profiles; rule B.6 explicitly permits historical PetFinder.my datasets
hosted on Kaggle); (2) City of Austin Animal Center intakes and
outcomes, public open data (42,196 matched dog/cat records).

**Long-stay risk (fundraising targeting).** Predicting
AdoptionSpeed ≥ 3 (adopted after 30 days or never; base rate 49.7%)
from listing-time features — age, fee, photo/video count, description
length, vaccination/sterilisation/health, size, breed and colour
groups — an ensemble of L2 logistic regression and gradient boosting
reaches 5-fold cross-validated AUC **0.678** (folds 0.668–0.684), log
loss 0.646 versus 0.693 for the prevalence baseline, Brier 0.227, and
top-decile lift 1.61. A simple rule baseline (older + fewer photos)
reaches only AUC 0.572. Subgroup AUCs are consistent: dogs 0.681,
cats 0.668, seniors 0.690, black-coated animals 0.669 — the model does
not collapse on the hard-to-place groups it is meant to help, though
young animals (≤6 months, AUC 0.649) remain hardest to rank.

**Adoption outcome (matching prior).** Predicting adoption versus other
outcomes from Austin intake features — age, species, sex/altered status,
intake type and condition, breed group, colour, season — the same
ensemble reaches AUC **0.773** (folds 0.770–0.782), log loss 0.559
versus 0.671 baseline, top-decile lift 1.49. Predicted-probability
quintiles separate real outcomes cleanly: adoption rate rises from
21.4% in the lowest quintile to 88.5% in the highest. Cats (0.808)
are more predictable than dogs (0.735); seniors (0.728) and
black-coated animals (0.771) remain rankable.

**What this does not prove.** No public donor-level dataset exists, so
donor conversion personalisation is still validated only on clearly
labelled synthetic sessions (AUC 0.73, pipeline check only), and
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
a 10% relative lift is US$500 a month — roughly a month of food for a
small shelter — without asking any donor for more than they were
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
(1) record the 3-minute walkthrough and submit; (2) recruit pilot
shelters per the plan above; (3) run the A/B tests; (4) add
calibration, drift, and fairness monitoring before scaling. FurFund
AI's bet is simple: shelters do not need louder asks — they need the
right ask, to the right person, for the right animal.
