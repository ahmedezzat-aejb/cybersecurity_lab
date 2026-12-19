import csv
from pathlib import Path
rows=[
 {'scenario':'Office process starts PowerShell (synthetic hunt fixture)','technique_id':'T1059.001','technique':'PowerShell','test_executed':'No','telemetry_present':'Synthetic fixture only','detection_observed':'Not tested in SIEM','coverage':'Not tested'},
 {'scenario':'Unexpected local account creation (synthetic event fixture)','technique_id':'T1136.001','technique':'Create Account: Local Account','test_executed':'No','telemetry_present':'Synthetic fixture only','detection_observed':'Matched by toy offline script only','coverage':'Simulation only'},
 {'scenario':'Unexpected group member change (synthetic incident fixture)','technique_id':'T1098','technique':'Account Manipulation','test_executed':'No','telemetry_present':'Invented timeline event','detection_observed':'Not tested in SIEM','coverage':'Not tested'}]
p=Path(__file__).with_name('coverage.csv')
with p.open('w',newline='',encoding='utf-8') as f:w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print(f'Wrote {len(rows)} explicitly untested/simulated mappings to {p.name}')
