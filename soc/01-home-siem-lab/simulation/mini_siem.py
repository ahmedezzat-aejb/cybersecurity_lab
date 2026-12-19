"""Tiny offline parser/detector for synthetic JSON events; not a SIEM."""
import json
from pathlib import Path
logs=[{'ts':'2026-12-20T10:00:00Z','host':'WIN-DEMO','source':'Security','event_id':4625,'user':'labuser'},{'ts':'2026-12-20T10:00:03Z','host':'WIN-DEMO','source':'Security','event_id':4625,'user':'labuser'},{'ts':'2026-12-20T10:01:00Z','host':'WIN-DEMO','source':'Security','event_id':4720,'user':'new-demo'},{'ts':'2026-12-20T10:02:00Z','host':'LINUX-DEMO','source':'auth.log','event_id':'ssh_failed','user':'demo'}]
counts={}
for e in logs:
 if e['event_id']==4625:counts[e['user']]=counts.get(e['user'],0)+1
alerts=[]
for user,n in counts.items():
 if n>=2:alerts.append({'rule':'repeated-failed-login-demo','user':user,'count':n,'severity':'low (synthetic threshold)' })
for e in logs:
 if e['event_id']==4720:alerts.append({'rule':'new-local-user-demo','user':e['user'],'timestamp':e['ts']})
out={'sources':['synthetic Windows Security JSON','synthetic Linux auth record'],'ingested_count':len(logs),'alert_count':len(alerts),'alerts':alerts,'limitations':['offline script, not Wazuh/Splunk/Elastic','synthetic fixtures, no agents or host logs','threshold and mappings are teaching examples']}
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))

