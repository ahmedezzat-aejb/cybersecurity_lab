import json
from pathlib import Path
events=[{'time':'2026-12-20T09:00:00Z','event':'failed_login','user':'demo-user','source':'192.0.2.8'},{'time':'2026-12-20T09:02:00Z','event':'successful_login','user':'demo-user','source':'192.0.2.8'},{'time':'2026-12-20T09:03:00Z','event':'new_admin_group_member','user':'demo-user','actor':'demo-admin'},{'time':'2026-12-20T09:08:00Z','event':'endpoint_alert','host':'DEMO-HOST','rule':'synthetic-admin-change'}]
events.sort(key=lambda e:e['time'])
out={'case':'Synthetic tabletop; not Boss of the SOC data','timezone':'UTC','timeline':events,'assessment':'The fixture sequence shows a login followed by an admin-group change and alert. It does not prove compromise or root cause.','limitations':['invented events','no BOTS/SIEM/endpoint data','no actor attribution possible']}
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
