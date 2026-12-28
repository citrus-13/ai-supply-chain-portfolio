"""Reproducible, dependency-free fulfillment-risk case study. Entirely synthetic data."""
from dataclasses import dataclass, asdict
import math
import random
from typing import Iterable

REGIONS=('France','Germany','Belgium','Netherlands')
PARTNERS=('Partner A','Partner B','Partner C')
FEATURES=('dispatch_age_hours','last_event_age_hours','missing_first_scan','failed_attempt','prior_partner_delay_pct')

@dataclass(frozen=True)
class Shipment:
    shipment_id: str
    region: str
    partner: str
    dispatch_age_hours: int
    last_event_age_hours: int
    missing_first_scan: int
    failed_attempt: int
    prior_partner_delay_pct: int
    actual_late: int

    def features(self):
        # Outcome, identifier and country are not features. No target leakage.
        return (1.0, self.dispatch_age_hours/72, self.last_event_age_hours/72,
                self.missing_first_scan, self.failed_attempt, self.prior_partner_delay_pct/30)


def sigmoid(z):
    z=max(-60,min(60,z)); return 1/(1+math.exp(-z))


def generate(n=480, seed=7312026):
    if n < 8: raise ValueError('Need at least eight simulated shipments')
    rng=random.Random(seed)
    shipments=[]
    for i in range(n):
        region=rng.choice(REGIONS); partner=rng.choice(PARTNERS)
        age=rng.randint(3,70); last=rng.randint(1,age)
        missing=int(rng.random() < (.25 if partner=='Partner C' else .11))
        if missing: last=age
        failed=int(not missing and rng.random()<.18)
        prior=rng.randint(3,20)+(9 if partner=='Partner C' else 0)
        # Synthetic generative mechanism, unknown to the model. Includes noise.
        latent=-4.5+.047*age+.025*last+1.55*missing+1.15*failed+.052*prior+(.7 if age>50 and missing else 0)
        y=int(rng.random()<sigmoid(latent))
        shipments.append(Shipment(f'SIM-{i+1:04}', region, partner, age,last,missing,failed,prior,y))
    return shipments


def validate(rows):
    assert len({r.shipment_id for r in rows})==len(rows), 'duplicate shipment ID'
    for r in rows:
        assert r.region in REGIONS and r.partner in PARTNERS
        assert 0<r.last_event_age_hours<=r.dispatch_age_hours<=72
        assert 0<=r.prior_partner_delay_pct<=100
        assert all(v in (0,1) for v in (r.missing_first_scan,r.failed_attempt,r.actual_late))
        assert not(r.missing_first_scan and r.failed_attempt), 'inconsistent event history'


def split(rows):
    return [r for i,r in enumerate(rows) if i%4!=0], [r for i,r in enumerate(rows) if i%4==0]


def fit(rows, steps=1100, lr=.8):
    weights=[0.0]*6
    for _ in range(steps):
        grad=[0.0]*6
        for row in rows:
            x=row.features(); error=sigmoid(sum(a*b for a,b in zip(x,weights)))-row.actual_late
            for j in range(len(x)): grad[j]+=error*x[j]
        for j in range(6):weights[j]-=lr*grad[j]/len(rows)
    return weights


def probability(r, weights):
    return sigmoid(sum(v*w for v,w in zip(r.features(),weights)))


def explain(r, weights):
    impacts=sorted(zip(FEATURES,(v*w for v,w in zip(r.features()[1:],weights[1:]))),key=lambda p:p[1],reverse=True)
    return [name for name,contribution in impacts if contribution>0][:2]


def follow_up(r):
    # Transparent operational rules, not a generative model.
    if r.missing_first_scan: return 'Verify handover and request physical scan.'
    if r.failed_attempt: return 'Review failed delivery and confirm next delivery option.'
    if r.last_event_age_hours>36: return 'Request latest event and verify estimated arrival.'
    return 'Monitor shipment and check promised delivery time.'


def evaluate(rows, scores, threshold=.5):
    if not 0<=threshold<=1: raise ValueError('threshold must be between 0 and 1')
    tp=tn=fp=fn=0
    for r,p in zip(rows,scores):
        pred=p>=threshold
        if pred and r.actual_late: tp+=1
        elif pred: fp+=1
        elif r.actual_late: fn+=1
        else: tn+=1
    assert tp+tn+fp+fn==len(rows), 'scores must cover every evaluation row'
    return {'rows':len(rows),'flagged':tp+fp,'observed_late':tp+fn,'tp':tp,'tn':tn,'fp':fp,'fn':fn,
        'accuracy':(tp+tn)/max(1,len(rows)),'precision':tp/max(1,tp+fp),'recall':tp/max(1,tp+fn)}
