import json, subprocess, sys, time, urllib.request
from pathlib import Path
root=Path(__file__).resolve().parents[1]
p=subprocess.Popen([sys.executable,str(root/'app/server.py'),'18765'],stdout=subprocess.PIPE,text=True)
try:
 for _ in range(120):
  try:
   health=json.load(urllib.request.urlopen('http://127.0.0.1:18765/api/health',timeout=2)); break
  except Exception: time.sleep(.5)
 else: raise RuntimeError('server did not start within 60s')
 if False: health=json.load(urllib.request.urlopen('http://127.0.0.1:18765/api/health'))
 assert health['ok'] and health['payments']=='simulated'
 campaigns=json.load(urllib.request.urlopen('http://127.0.0.1:18765/api/campaigns'))['campaigns']
 assert len(campaigns)==3 and all(c['recommendation']['recommended']['ask_amount_rm']>0 for c in campaigns)
 req=urllib.request.Request('http://127.0.0.1:18765/api/donate',data=json.dumps({'campaign_id':'demo-milo','amount_rm':30}).encode(),headers={'Content-Type':'application/json'})
 donation=json.load(urllib.request.urlopen(req)); assert donation['status']=='simulated_success'
 assert health['primary_model']['validation']['n']==14993
 campaigns_sorted=[c['longstay']['longstay_risk'] for c in campaigns]
 assert campaigns_sorted==sorted(campaigns_sorted,reverse=True), campaigns_sorted
 assert all('synthetic' in c['recommendation']['data_notice'].lower() for c in campaigns)
 req=urllib.request.Request('http://127.0.0.1:18765/api/longstay',data=json.dumps({'species':'dog','age_months':108,'photo_amt':2,'color':'black','description':'Senior dog.'}).encode(),headers={'Content-Type':'application/json'})
 ls=json.load(urllib.request.urlopen(req)); assert 0<ls['longstay_risk']<1 and ls['reasons_raising_risk'], ls
 print('API tests passed',health['primary_model']['validation'],'longstay example',ls['longstay_risk'])
finally:p.terminate()
