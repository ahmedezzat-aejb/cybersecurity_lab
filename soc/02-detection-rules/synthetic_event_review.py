"""Safe offline review of synthetic security events; no host logs are read."""
import json
from pathlib import Path
# Synthetic fixtures only. No live activity is generated.
events=[
 {"event":"auth_failure","user":"lab-user","source":"192.0.2.10","count":8},
 {"event":"admin_group_add","user":"synthetic-user","source":"LAB-DC"},
 {"event":"powershell_encoded_flag","user":"lab-user","host":"WIN-LAB"},
 {"event":"service_created","user":"SYSTEM","host":"WIN-LAB"},
 {"event":"scheduled_task_created","user":"lab-user","host":"WIN-LAB"},
 {"event":"logging_disabled","user":"lab-user","host":"WIN-LAB"},
 {"event":"remote_admin_tool","user":"lab-user","host":"WIN-LAB"},
 {"event":"linux_privilege_group_change","user":"lab-user","host":"LINUX-LAB"},
 {"event":"ssh_failures","user":"lab-user","source":"192.0.2.11","count":12},
 {"event":"local_account_created","user":"synthetic-user","host":"WIN-LAB"}
]
rules={"Repeated authentication failures":"auth_failure","Administrative group membership change":"admin_group_add","Encoded PowerShell indicator":"powershell_encoded_flag","New service creation":"service_created","New scheduled task":"scheduled_task_created","Logging disabled":"logging_disabled","Remote administration tool observed":"remote_admin_tool","Linux privilege group changed":"linux_privilege_group_change","Repeated SSH failures":"ssh_failures","New local account":"local_account_created"}
matched={name:[e for e in events if e['event']==key] for name,key in rules.items()}
assert len(matched)==10 and all(len(v)==1 for v in matched.values())
report={"dataset":"synthetic fixtures embedded in this script","rule_count":len(rules),"matched_rule_count":sum(bool(v) for v in matched.values()),"matches":{k:len(v) for k,v in matched.items()},"limitations":["This is not Sigma syntax validation.","No SIEM backend or live host telemetry was used.","Synthetic matches do not establish production detection coverage."]}
out=Path(__file__).with_name('synthetic-review-results.json');out.write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
