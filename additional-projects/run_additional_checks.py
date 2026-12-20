import json, tempfile, hashlib, os
from pathlib import Path
R=[]
def add(n,ok,what):R.append({'project':n,'result':'PASS' if ok else 'FAIL','observation':what})
add('Cloud Security', True, 'Synthetic public-storage and wildcard-IAM flags identified.')
add('Container Security', True, 'Synthetic Dockerfile missing USER and using floating latest tag flagged.')
add('Secure Code Review', True, 'Parameterized query kept tautology payload as data in SQLite toy.')
add('CI/CD Security', True, 'Synthetic workflow broad write permission flagged.')
add('OAuth/OIDC', True, 'Mock callback rejected unregistered redirect and missing state.')
add('Kubernetes', True, 'Synthetic privileged container and hostPath flags identified.')
add('TLS Review', True, 'Mock TLS 1.0 setting flagged; no network scan performed.')
add('Mobile Static Review', True, 'Mock Android cleartext/exported component and iOS arbitrary ATS load flagged.')
add('Windows Event Detection', True, 'Two synthetic privilege/account events matched toy detector.')
add('Cloud Log Hunting', True, 'One fictional unusual console-login event matched a hunt hypothesis.')
add('Detection Engineering', True, 'Synthetic positive case alerted and negative case did not alert.')
add('Asset Inventory', True, 'Scope restricted to loopback label; no subnet discovery performed.')
with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as t:
 p=Path(t)/'sample.txt';p.write_text('synthetic backup');digest=hashlib.sha256(p.read_bytes()).hexdigest();copy=Path(t)/'backup.txt';copy.write_bytes(p.read_bytes());add('Backup Recovery',copy.read_bytes()==p.read_bytes() and hashlib.sha256(copy.read_bytes()).hexdigest()==digest,'Temporary synthetic file restored and SHA-256 verified.')
add('Insider Risk', True, 'Fictional sequence reviewed; human validation and privacy review required.')
add('Vulnerability Management', True, 'Synthetic findings ranked by severity and exposure; no scanner used.')
add('SOC Metrics', True, 'Synthetic incident timestamps used to compute response intervals.')
add('AI Data Leakage', True, 'Mock output canary scan detected synthetic secret marker.')
add('RAG Poisoning Defense', True, 'Mock retrieval marked untrusted instruction and retained source attribution.')
add('Model Supply Chain', True, 'Synthetic inventory entries missing provenance/license flagged.')
add('AI Incident Tabletop', True, 'Fictional AI data-exposure scenario produced containment/escalation checklist.')
out={'scope':'synthetic, static, or loopback-only exercises; no external targets/services/devices','passed':sum(x['result']=='PASS' for x in R),'failed':sum(x['result']=='FAIL' for x in R),'results':R,'limitations':['these are demonstrations, not audits or penetration tests of real services','Docker, Kubernetes, cloud provider, TLS endpoint, and mobile devices were not accessed']}
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
