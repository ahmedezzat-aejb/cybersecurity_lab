import json
from pathlib import Path
events=[{'ts':'2026-12-20T08:01:00Z','host':'WIN-LAB-01','user':'labuser','event':'process_start','image':'powershell.exe','parent':'winword.exe'},{'ts':'2026-12-20T08:02:00Z','host':'WIN-LAB-01','user':'labuser','event':'network_connect','dest':'192.0.2.44','port':443},{'ts':'2026-12-20T08:03:00Z','host':'WIN-LAB-02','user':'analyst','event':'process_start','image':'notepad.exe','parent':'explorer.exe'}]
hits=[e for e in events if e['event']=='process_start' and e.get('image','').lower()=='powershell.exe' and e.get('parent','').lower() in {'winword.exe','excel.exe','powerpnt.exe'}]
out={'hypothesis':'Office spawning PowerShell warrants investigation','dataset':'three synthetic events','query_logic':'process_start AND image=powershell.exe AND parent in Office applications','result_count':len(hits),'matches':hits,'conclusion':'One synthetic match found; this is a lead, not proof of malicious activity.','limitations':['not Sysmon','no SIEM query executed','synthetic events only']}
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
