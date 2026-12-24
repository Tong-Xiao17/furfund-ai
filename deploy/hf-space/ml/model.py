"""Real ML model trained on clearly-labelled synthetic data.

No PetFinder.my site/app/API data is used. The synthetic generator encodes
plausible fundraising relationships solely to prototype and validate the
pipeline; it must be replaced or calibrated with consented first-party data
before any real deployment.
"""
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np

FEATURES = ["urgency","medical_need","story_quality","photo_quality","social_proof",
            "donor_affinity","ask_amount_rm","channel_social","weekend","senior_animal"]

def generate(n=6000, seed=42):
    rng=np.random.default_rng(seed)
    urgency=rng.beta(2,2,n); medical=rng.beta(2,3,n); story=rng.beta(3,2,n)
    photo=rng.beta(3,2,n); social=rng.beta(2,4,n); affinity=rng.beta(2,3,n)
    ask=rng.choice([10,20,30,50,80,120],n,p=[.2,.3,.25,.15,.07,.03]).astype(float)
    channel=rng.binomial(1,.55,n); weekend=rng.binomial(1,.28,n); senior=rng.binomial(1,.22,n)
    X=np.column_stack([urgency,medical,story,photo,social,affinity,ask,channel,weekend,senior])
    logit=(-3.55+1.15*urgency+0.9*medical+0.85*story+0.65*photo+0.75*social
           +1.35*affinity-0.012*ask+0.28*channel+0.18*weekend+0.35*senior
           +0.55*urgency*affinity+0.4*story*photo)
    p=1/(1+np.exp(-logit)); y=rng.binomial(1,p)
    amount=np.where(y, np.maximum(5,rng.normal(ask*0.92,ask*0.28)),0)
    return X,y,amount,p

def transform(X):
    X=np.asarray(X,dtype=float).copy(); X[:,6]=np.log1p(X[:,6])/5
    inter=np.column_stack([X[:,0]*X[:,5],X[:,2]*X[:,3],X[:,0]*X[:,1]])
    return np.column_stack([np.ones(len(X)),X,inter])

def train(X,y,epochs=900,lr=.08,l2=.002):
    Z=transform(X); w=np.zeros(Z.shape[1])
    for _ in range(epochs):
        p=1/(1+np.exp(-Z@w)); grad=Z.T@(p-y)/len(y)+l2*np.r_[0,w[1:]]
        w-=lr*grad
    return w

def predict(w,X): return 1/(1+np.exp(-transform(X)@w))

def auc(y,p):
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    # average ranks for ties
    _,inv,counts=np.unique(p,return_inverse=True,return_counts=True)
    sums=np.bincount(inv,weights=ranks); ranks=sums[inv]/counts[inv]
    pos=y.sum(); neg=len(y)-pos
    return float((ranks[y==1].sum()-pos*(pos+1)/2)/(pos*neg))

def evaluate(seed=42):
    X,y,amount,_=generate(seed=seed); rng=np.random.default_rng(seed)
    idx=rng.permutation(len(y)); cut=int(.8*len(y)); tr,te=idx[:cut],idx[cut:]
    w=train(X[tr],y[tr]); p=predict(w,X[te]); base=np.repeat(y[tr].mean(),len(te))
    metrics={
      "data_source":"synthetic generator in ml/model.py; no PetFinder.my data",
      "n":len(y),"train_n":len(tr),"test_n":len(te),"positive_rate":round(float(y.mean()),4),
      "auc":round(auc(y[te],p),4),"baseline_auc":0.5,
      "log_loss":round(float(-np.mean(y[te]*np.log(np.clip(p,1e-9,1))+(1-y[te])*np.log(np.clip(1-p,1e-9,1)))),4),
      "baseline_log_loss":round(float(-np.mean(y[te]*np.log(base)+(1-y[te])*np.log(1-base))),4),
      "brier":round(float(np.mean((p-y[te])**2)),4),
      "top_decile_lift":round(float(y[te][p>=np.quantile(p,.9)].mean()/y[te].mean()),3),
    }
    return w,metrics

def recommend(w,features):
    options=[]
    for ask in [10,20,30,50,80,120]:
        row=[features.get(f,0) for f in FEATURES]; row[6]=ask
        prob=float(predict(w,[row])[0]); expected=prob*ask
        options.append({"ask_amount_rm":ask,"conversion_probability":round(prob,4),
                        "expected_value_rm":round(expected,2)})
    best=max(options,key=lambda x:x["expected_value_rm"])
    return {"recommended":best,"options":options,
            "copy_variant":"urgent_medical" if features.get("urgency",0)>.65 else "hopeful_story",
            "explanation":"Ask amount maximises predicted conversion × amount; model is a synthetic-data prototype."}

if __name__=="__main__":
    w,metrics=evaluate(); out=Path(__file__).with_name("model.json")
    out.write_text(json.dumps({"features":FEATURES,"weights":w.tolist(),"metrics":metrics},indent=2))
    print(json.dumps(metrics,indent=2))
