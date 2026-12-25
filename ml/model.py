"""Real ML model trained on clearly-labelled synthetic data.

No PetFinder.my site/app/API data is used. The synthetic generator encodes
plausible fundraising relationships solely to prototype and validate the
pipeline; it must be replaced or calibrated with consented first-party data
before any real deployment.

Round 8 (2026-12-25) fix: the previous generator's ask-amount effect was so
weak (-0.012 logit per RM, no donor-type interaction) that expected value
(conversion x amount) rose monotonically to the RM120 cap for every input:
20,000 random inputs all recommended RM120. The generator now encodes an
explicit ASSUMED price-sensitivity structure (assumptions, not findings):

    sensitivity per RM = 0.040 - 0.020 * donor_affinity
                               - 0.015 * returning_donor

i.e. a first-time visitor with zero affinity loses 0.040 logit per RM of
ask; higher affinity and returning-donor status reduce that sensitivity
(minimum 0.005). Returning donors also get +0.25 logit at any ask. These
coefficients are design assumptions for the synthetic prototype; they are
not estimated from real donors and must not be reported as real effects.
The model below learns from generated sessions only; no card's amount is
assigned directly.
"""
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np

FEATURES = ["urgency","medical_need","story_quality","photo_quality","social_proof",
            "donor_affinity","ask_amount_rm","channel_social","weekend","senior_animal",
            "returning_donor"]
ASK_OPTIONS = [10,20,30,50,80,120]
# Assumed generator coefficients (see module docstring). Not real findings.
ASSUMPTIONS = {
    "returning_donor_share": 0.35,
    "ask_sensitivity_per_rm_base": 0.040,
    "ask_sensitivity_reduction_per_affinity": 0.020,
    "ask_sensitivity_reduction_returning_donor": 0.015,
    "returning_donor_logit_bonus": 0.25,
    "note": "Assumed synthetic-data coefficients, not estimated from real donors.",
}

def generate(n=6000, seed=42):
    rng=np.random.default_rng(seed)
    urgency=rng.beta(2,2,n); medical=rng.beta(2,3,n); story=rng.beta(3,2,n)
    photo=rng.beta(3,2,n); social=rng.beta(2,4,n); affinity=rng.beta(2,3,n)
    ask=rng.choice(ASK_OPTIONS,n,p=[.2,.3,.25,.15,.07,.03]).astype(float)
    channel=rng.binomial(1,.55,n); weekend=rng.binomial(1,.28,n); senior=rng.binomial(1,.22,n)
    returning=rng.binomial(1,ASSUMPTIONS["returning_donor_share"],n).astype(float)
    X=np.column_stack([urgency,medical,story,photo,social,affinity,ask,channel,weekend,senior,returning])
    sensitivity=(ASSUMPTIONS["ask_sensitivity_per_rm_base"]
                 -ASSUMPTIONS["ask_sensitivity_reduction_per_affinity"]*affinity
                 -ASSUMPTIONS["ask_sensitivity_reduction_returning_donor"]*returning)
    logit=(-3.9+1.15*urgency+0.9*medical+0.85*story+0.65*photo+0.75*social
           +1.35*affinity-sensitivity*ask
           +ASSUMPTIONS["returning_donor_logit_bonus"]*returning
           +0.28*channel+0.18*weekend+0.35*senior
           +0.55*urgency*affinity+0.4*story*photo)
    p=1/(1+np.exp(-logit)); y=rng.binomial(1,p)
    amount=np.where(y, np.maximum(5,rng.normal(ask*0.92,ask*0.28)),0)
    return X,y,amount,p

def transform(X):
    X=np.asarray(X,dtype=float).copy(); ask=X[:,6]/100.0
    # Interactions let the model express donor-type x amount and
    # affinity x amount price sensitivity instead of one weak ask slope.
    inter=np.column_stack([X[:,0]*X[:,5],X[:,2]*X[:,3],X[:,0]*X[:,1],
                           ask*X[:,10],ask*X[:,5]])
    X[:,6]=ask
    return np.column_stack([np.ones(len(X)),X,inter])

def train(X,y,l2=0.01,iterations=50):
    """Logistic regression by Newton/IRLS with a weak ridge.

    The previous fixed-step gradient descent (900 epochs, lr=0.08) had not
    converged on the ask-amount terms and shrank the price sensitivity
    toward zero, which is part of why every recommendation hit the cap.
    Newton steps converge in a few iterations on this small design matrix.
    l2 is on the summed-loss scale (weak; only stabilises collinearity
    between ask and its interactions).
    """
    Z=transform(X); w=np.zeros(Z.shape[1])
    reg=np.eye(len(w))*l2; reg[0,0]=0.0
    for _ in range(iterations):
        p=1/(1+np.exp(-Z@w)); grad=Z.T@(p-y)+reg@w
        weights=p*(1-p); hess=(Z*weights[:,None]).T@Z+reg
        step=np.linalg.solve(hess,grad); w=w-step
        if np.max(np.abs(step))<1e-10:
            break
    return w

def predict(w,X): return 1/(1+np.exp(-transform(X)@w))

def auc(y,p):
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    # average ranks for ties
    _,inv,counts=np.unique(p,return_inverse=True,return_counts=True)
    sums=np.bincount(inv,weights=ranks); ranks=sums[inv]/counts[inv]
    pos=y.sum(); neg=len(y)-pos
    return float((ranks[y==1].sum()-pos*(pos+1)/2)/(pos*neg))

def _log_loss(y,p):
    p=np.clip(p,1e-9,1-1e-9)
    return float(-np.mean(y*np.log(p)+(1-y)*np.log(1-p)))

def expected_value_comparison(w,n=20000,seed=20251225):
    """Model-predicted expected value: recommended ask vs fixed RM30.

    Both numbers are computed from the same synthetic-data model on
    synthetic inputs, so the gap only shows the recommender uses the
    assumed price-sensitivity structure; it is not evidence of real lift.
    """
    X,_,_,_=generate(n=n,seed=seed)
    ev=np.column_stack([predict(w,np.column_stack([X[:,:6],np.full(n,a),X[:,7:]]))*a
                        for a in ASK_OPTIONS])
    recommended=ev.max(axis=1); fixed=ev[:,ASK_OPTIONS.index(30)]
    best=np.array(ASK_OPTIONS)[ev.argmax(axis=1)]
    def summary(mask):
        return {"n":int(mask.sum()),
                "recommended_mean_expected_value_rm":round(float(recommended[mask].mean()),3),
                "fixed_rm30_mean_expected_value_rm":round(float(fixed[mask].mean()),3),
                "recommended_ask_distribution":{str(a):int((best[mask]==a).sum()) for a in ASK_OPTIONS}}
    return {"data_source":"synthetic generator in ml/model.py; model-predicted, not real donations",
            "n":n,"seed":seed,
            "all":summary(np.ones(n,dtype=bool)),
            "first_time_visitor":summary(X[:,10]==0),
            "returning_donor":summary(X[:,10]==1)}

def evaluate(seed=42):
    X,y,amount,_=generate(seed=seed); rng=np.random.default_rng(seed)
    idx=rng.permutation(len(y)); cut=int(.8*len(y)); tr,te=idx[:cut],idx[cut:]
    w=train(X[tr],y[tr]); p=predict(w,X[te]); base=np.repeat(y[tr].mean(),len(te))
    metrics={
      "data_source":"synthetic generator in ml/model.py; no PetFinder.my data",
      "assumptions":ASSUMPTIONS,
      "n":len(y),"train_n":len(tr),"test_n":len(te),"positive_rate":round(float(y.mean()),4),
      "auc":round(auc(y[te],p),4),"baseline_auc":0.5,
      "log_loss":round(_log_loss(y[te],p),4),
      "baseline_log_loss":round(_log_loss(y[te],base),4),
      "brier":round(float(np.mean((p-y[te])**2)),4),
      "top_decile_lift":round(float(y[te][p>=np.quantile(p,.9)].mean()/y[te].mean()),3),
      "expected_value_vs_fixed_rm30":expected_value_comparison(w),
    }
    return w,metrics

def recommend(w,features):
    features=dict(features)
    if "donor_type" in features:
        features["returning_donor"]=1 if features["donor_type"]=="returning" else 0
    options=[]
    for ask in ASK_OPTIONS:
        row=[features.get(f,0) for f in FEATURES]; row[6]=ask
        prob=float(predict(w,[row])[0]); expected=prob*ask
        options.append({"ask_amount_rm":ask,"conversion_probability":round(prob,4),
                        "expected_value_rm":round(expected,2)})
    best=max(options,key=lambda x:x["expected_value_rm"])
    return {"recommended":best,"options":options,
            "donor_type":"returning" if features.get("returning_donor") else "first_time",
            "copy_variant":"urgent_medical" if features.get("urgency",0)>.65 else "hopeful_story",
            "explanation":"Ask amount maximises predicted conversion x amount under the "
                          "synthetic-data prototype's assumed price sensitivity "
                          "(first-time visitors more sensitive to high asks than "
                          "returning donors); not validated on real donors."}

if __name__=="__main__":
    w,metrics=evaluate(); out=Path(__file__).with_name("model.json")
    out.write_text(json.dumps({"features":FEATURES,"weights":w.tolist(),"metrics":metrics},indent=2))
    print(json.dumps(metrics,indent=2))
