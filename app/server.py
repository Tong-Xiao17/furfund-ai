#!/usr/bin/env python3
"""FurFund AI demo server. Payments are simulated; no real money moves.

Primary model: long-stay risk (ml/longstay.py), trained on Kaggle-hosted
historical PetFinder.my data; it scores newly entered animals and decides
fundraising priority order. Donation-ask (ml/model.py) and adoption-match
(ml/match.py) are synthetic-data prototypes, labelled as such in every
response and on the page.
"""
import json, sys
from urllib.parse import urlparse, parse_qs
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from ml.model import FEATURES, recommend
from ml.match import CATALOG, rank_matches
from ml.longstay import load_model, score_longstay
MATCH_MODEL=json.loads((ROOT/'ml/match_model.json').read_text()); MW=MATCH_MODEL['weights']
MODEL=json.loads((ROOT/'ml/model.json').read_text()); W=MODEL['weights']
LONGSTAY_MODEL=load_model()
CAMPAIGNS=[
 {"id":"demo-milo","animal":"Milo (fictional demo)","need":"Emergency vet care","goal_rm":1800,"raised_rm":1240,
  "features":{"urgency":.9,"medical_need":.95,"story_quality":.82,"photo_quality":.78,"social_proof":.45,"donor_affinity":.65,"channel_social":1,"weekend":0,"senior_animal":0},
  "animal_profile":{"species":"cat","age_months":24,"fee_rm":0,"photo_amt":3,"video_amt":0,"description":"Milo needs urgent surgery and a quiet foster home.","gender":"male","vaccinated":"yes","sterilized":"yes","health":"minor","maturity_size":"small","fur_length":"short","color":"orange","quantity":1}},
 {"id":"demo-luna","animal":"Luna (fictional demo)","need":"Food and vaccination","goal_rm":900,"raised_rm":610,
  "features":{"urgency":.45,"medical_need":.35,"story_quality":.9,"photo_quality":.88,"social_proof":.7,"donor_affinity":.55,"channel_social":1,"weekend":1,"senior_animal":0},
  "animal_profile":{"species":"dog","age_months":12,"fee_rm":100,"photo_amt":6,"video_amt":1,"description":"Luna is a cheerful young dog who loves people, walks, and learning new tricks every day!","gender":"female","vaccinated":"yes","sterilized":"yes","health":"healthy","maturity_size":"medium","fur_length":"short","color":"brown","quantity":1}},
 {"id":"demo-bao","animal":"Bao (fictional demo)","need":"Senior care and medication","goal_rm":1500,"raised_rm":430,
  "features":{"urgency":.7,"medical_need":.8,"story_quality":.72,"photo_quality":.66,"social_proof":.25,"donor_affinity":.5,"channel_social":0,"weekend":0,"senior_animal":1},
  "animal_profile":{"species":"dog","age_months":108,"fee_rm":0,"photo_amt":2,"video_amt":0,"description":"Bao is a senior dog on daily medication.","gender":"male","vaccinated":"yes","sterilized":"yes","health":"minor","maturity_size":"large","fur_length":"medium","color":"black","quantity":1}},
]
DONATIONS=[]
SYNTHETIC_NOTICE=("Synthetic-data prototype (pipeline check only); "
                  "not validated on real donor/adopter outcomes.")
def campaign_view(c,donor_type='first_time'):
 x=dict(c)
 x['longstay']=score_longstay(LONGSTAY_MODEL,c['animal_profile'])
 # Fundraising order stays long-stay risk only; donor type changes the
 # synthetic prototype's suggested ask, never the order.
 features=dict(c['features']); features['donor_type']=donor_type
 x['recommendation']=recommend(W,features)
 x['recommendation']['data_notice']=SYNTHETIC_NOTICE
 return x
class H(BaseHTTPRequestHandler):
 def send_json(self,obj,status=200):
  body=json.dumps(obj).encode(); self.send_response(status)
  self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
 def do_GET(self):
  if self.path=='/api/health':
   return self.send_json({'ok':True,'payments':'simulated',
    'primary_model':{'name':'long-stay risk','validation':LONGSTAY_MODEL.get('validation'),
                     'trained_on':LONGSTAY_MODEL.get('trained_on')},
    'synthetic_prototypes':{'donation_ask':MODEL['metrics'],'adoption_match':MATCH_MODEL['metrics']}})
  if urlparse(self.path).path=='/api/campaigns':
   donor_type=parse_qs(urlparse(self.path).query).get('donor_type',['first_time'])[0]
   if donor_type not in ('first_time','returning'): donor_type='first_time'
   out=[campaign_view(c,donor_type) for c in CAMPAIGNS]
   # Fundraising priority order is decided by the real-data long-stay model.
   out.sort(key=lambda c:c['longstay']['longstay_risk'],reverse=True)
   for i,c in enumerate(out): c['fundraising_priority_rank']=i+1
   return self.send_json({'campaigns':out,'donor_type':donor_type,
    'priority_basis':'Sorted by long-stay risk (real historical PetFinder.my data model), highest first.',
    'data_notice':'Fictional demo campaigns. Long-stay risk is a real-data model; donation-ask amounts are a synthetic-data prototype.'})
  if self.path=='/api/longstay/options':
   return self.send_json({'categories':LONGSTAY_MODEL.get('categories',{}),
    'validation':LONGSTAY_MODEL.get('validation'),'trained_on':LONGSTAY_MODEL.get('trained_on')})
  if self.path=='/api/animals':
   return self.send_json({'animals':CATALOG,'data_notice':'Fictional demo catalog; '+SYNTHETIC_NOTICE,'match_metrics':MATCH_MODEL['metrics']})
  if self.path in ('/','/index.html'):
   body=(Path(__file__).with_name('index.html')).read_bytes(); self.send_response(200)
   self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body); return
  self.send_json({'error':'not found'},404)
 def do_POST(self):
  length=int(self.headers.get('Content-Length',0))
  try: data=json.loads(self.rfile.read(length) or b'{}')
  except Exception: return self.send_json({'error':'invalid JSON'},400)
  if self.path=='/api/longstay':
   return self.send_json(score_longstay(LONGSTAY_MODEL,data))
  if self.path=='/api/recommend':
   features={f:float(data.get(f,0)) for f in FEATURES if f!='ask_amount_rm'}
   if data.get('donor_type') in ('first_time','returning'):
    features['donor_type']=data['donor_type']
   out=recommend(W,features); out['data_notice']=SYNTHETIC_NOTICE
   return self.send_json(out)
  if self.path=='/api/match':
   defaults={'activity':.5,'home_size':.5,'experience':.5,'hours_alone':6,'affection_wanted':.7,'grooming_tolerance':.5,'preferred_age_years':3,'medical_capacity':.5}
   adopter={k:float(data.get(k,v)) for k,v in defaults.items()}
   adopter['allergy']=data.get('allergy') if data.get('allergy') in ('cat','dog') else None
   out=rank_matches(MW,adopter); out['data_notice']=SYNTHETIC_NOTICE+' '+out.get('data_notice','')
   return self.send_json(out)
  if self.path=='/api/donate':
   amount=float(data.get('amount_rm',0)); cid=data.get('campaign_id')
   if amount<=0 or cid not in {c['id'] for c in CAMPAIGNS}: return self.send_json({'error':'invalid demo donation'},400)
   rec={'campaign_id':cid,'amount_rm':amount,'status':'simulated_success','receipt_id':f"DEMO-{len(DONATIONS)+1:04d}",
        'fee_disclosure':'Demo only: no real payment, no fee charged. Production must disclose platform and payment fees before donating.'}
   DONATIONS.append(rec); return self.send_json(rec)
  self.send_json({'error':'not found'},404)
 def log_message(self,*args): pass
if __name__=='__main__':
 port=int(sys.argv[1]) if len(sys.argv)>1 else 8765
 print(f'http://127.0.0.1:{port}'); ThreadingHTTPServer(('127.0.0.1',port),H).serve_forever()
