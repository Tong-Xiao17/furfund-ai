#!/usr/bin/env python3
"""Minimal testable fundraising system. Payments are simulated; no real money moves."""
import json, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from ml.model import FEATURES, recommend
from ml.match import CATALOG, rank_matches
MATCH_MODEL=json.loads((ROOT/'ml/match_model.json').read_text()); MW=MATCH_MODEL['weights']
MODEL=json.loads((ROOT/'ml/model.json').read_text()); W=MODEL['weights']
CAMPAIGNS=[
 {"id":"demo-milo","animal":"Milo (fictional demo)","need":"Emergency vet care","goal_rm":1800,"raised_rm":1240,
  "features":{"urgency":.9,"medical_need":.95,"story_quality":.82,"photo_quality":.78,"social_proof":.45,"donor_affinity":.65,"channel_social":1,"weekend":0,"senior_animal":0}},
 {"id":"demo-luna","animal":"Luna (fictional demo)","need":"Food and vaccination","goal_rm":900,"raised_rm":610,
  "features":{"urgency":.45,"medical_need":.35,"story_quality":.9,"photo_quality":.88,"social_proof":.7,"donor_affinity":.55,"channel_social":1,"weekend":1,"senior_animal":0}},
 {"id":"demo-bao","animal":"Bao (fictional demo)","need":"Senior care and medication","goal_rm":1500,"raised_rm":430,
  "features":{"urgency":.7,"medical_need":.8,"story_quality":.72,"photo_quality":.66,"social_proof":.25,"donor_affinity":.5,"channel_social":0,"weekend":0,"senior_animal":1}},
]
DONATIONS=[]
class H(BaseHTTPRequestHandler):
 def send_json(self,obj,status=200):
  body=json.dumps(obj).encode(); self.send_response(status)
  self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
 def do_GET(self):
  if self.path=='/api/health': return self.send_json({'ok':True,'payments':'simulated','model_metrics':MODEL['metrics']})
  if self.path=='/api/campaigns':
   out=[]
   for c in CAMPAIGNS:
    x=dict(c); x['recommendation']=recommend(W,c['features']); out.append(x)
   return self.send_json({'campaigns':out,'data_notice':'Fictional demo campaigns; no PetFinder.my listings or data.'})
  if self.path=='/api/animals':
   return self.send_json({'animals':CATALOG,'data_notice':'Fictional demo catalog; no PetFinder.my listings or data.','match_metrics':MATCH_MODEL['metrics']})
  if self.path in ('/','/index.html'):
   body=(Path(__file__).with_name('index.html')).read_bytes(); self.send_response(200)
   self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body); return
  self.send_json({'error':'not found'},404)
 def do_POST(self):
  length=int(self.headers.get('Content-Length',0)); data=json.loads(self.rfile.read(length) or b'{}')
  if self.path=='/api/recommend':
   features={f:float(data.get(f,0)) for f in FEATURES if f!='ask_amount_rm'}
   return self.send_json(recommend(W,features))
  if self.path=='/api/match':
   defaults={'activity':.5,'home_size':.5,'experience':.5,'hours_alone':6,'affection_wanted':.7,'grooming_tolerance':.5,'preferred_age_years':3,'medical_capacity':.5}
   adopter={k:float(data.get(k,v)) for k,v in defaults.items()}
   adopter['allergy']=data.get('allergy') if data.get('allergy') in ('cat','dog') else None
   return self.send_json(rank_matches(MW,adopter))
  if self.path=='/api/donate':
   amount=float(data.get('amount_rm',0)); cid=data.get('campaign_id')
   if amount<=0 or cid not in {c['id'] for c in CAMPAIGNS}: return self.send_json({'error':'invalid demo donation'},400)
   rec={'campaign_id':cid,'amount_rm':amount,'status':'simulated_success','receipt_id':f"DEMO-{len(DONATIONS)+1:04d}"}
   DONATIONS.append(rec); return self.send_json(rec)
  self.send_json({'error':'not found'},404)
 def log_message(self,*args): pass
if __name__=='__main__':
 port=int(sys.argv[1]) if len(sys.argv)>1 else 8765
 print(f'http://127.0.0.1:{port}'); ThreadingHTTPServer(('127.0.0.1',port),H).serve_forever()
