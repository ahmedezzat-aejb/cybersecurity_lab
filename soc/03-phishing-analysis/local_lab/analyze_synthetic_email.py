from email import policy
from email.parser import Parser
import json
from pathlib import Path
raw='''From: "Example Support" <support@example.invalid>\nReply-To: reply@example.invalid\nTo: analyst@example.invalid\nSubject: Synthetic training message\nAuthentication-Results: mx.example.invalid; spf=fail; dkim=none; dmarc=fail\nReceived: from mail.example.invalid (192.0.2.77) by mx.example.invalid\nContent-Type: text/plain; charset=utf-8\n\nTraining-only message. Visit hxxps://login[.]example[.]invalid to review.\n'''
msg=Parser(policy=policy.default).parsestr(raw)
auth=msg.get('Authentication-Results','')
findings={'from':msg.get('From'),'reply_to':msg.get('Reply-To'),'subject':msg.get('Subject'),'authentication_results':auth,'auth_failures':[x for x in ('spf=fail','dkim=none','dmarc=fail') if x in auth.lower()],'urls_defanged':['hxxps://login[.]example[.]invalid'],'assessment':'Synthetic training fixture has authentication failures and a Reply-To value; these indicators warrant review in a real investigation but prove nothing about a real sender.','limitations':['invented headers and domain','no attachment or external reputation lookup','not a real phishing email']}
Path(__file__).with_name('results.json').write_text(json.dumps(findings,indent=2),encoding='utf-8');print(json.dumps(findings,indent=2))
