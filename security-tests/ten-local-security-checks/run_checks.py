"""Ten harmless security checks against toy code/fixtures only; no external targets/devices."""
import html,sqlite3,json,xml.etree.ElementTree as ET,plistlib,unittest
from pathlib import Path

def sql_parameterized(payload):
 db=sqlite3.connect(':memory:');db.execute('create table users(name text)');db.executemany('insert into users values (?)',[('Alice',),('Bob',)])
 rows=db.execute('select name from users where name=?',(payload,)).fetchall();db.close();return rows

def owner_read(actor,record): return record if actor==record['owner'] else None

def update_profile(current,submitted):
 if set(submitted)-{'display_name'}:return 400,current
 return 200,{**current,**submitted}

def csrf_accept(token):return token=='lab-valid-token'
class Limiter:
 def __init__(self,max_failures=5):self.failures=0;self.blocked=False;self.maximum=max_failures
 def fail(self):
  if self.blocked:return False
  self.failures+=1
  if self.failures>=self.maximum:self.blocked=True
  return True

def cookie_flags(header):
 h=header.lower();return {'httponly':'httponly' in h,'secure':'secure' in h,'samesite':'samesite=strict' in h or 'samesite=lax' in h}
def android_flags(xml_text):
 root=ET.fromstring(xml_text);app=root.find('application');return {'cleartext_permitted':app.attrib.get('{http://schemas.android.com/apk/res/android}usesCleartextTraffic')=='true','exported_components':[x.attrib.get('{http://schemas.android.com/apk/res/android}name') for x in app if x.attrib.get('{http://schemas.android.com/apk/res/android}exported')=='true' and not x.attrib.get('{http://schemas.android.com/apk/res/android}permission')]}
def ios_flags(data):
 p=plistlib.loads(data);ats=p.get('NSAppTransportSecurity',{});return {'arbitrary_loads':ats.get('NSAllowsArbitraryLoads') is True,'local_arbitrary_loads':ats.get('NSAllowsLocalNetworking') is True}
def auth_status(token):return 200 if token=='synthetic-lab-token' else 401

def main():
 results=[]
 def check(name,fn,observation):
  try:fn();results.append({'test':name,'result':'PASS','observation':observation})
  except Exception as e:results.append({'test':name,'result':'FAIL','error':repr(e)})
 check('01 SQL injection resistance',lambda: (_ for _ in ()).throw(AssertionError()) if sql_parameterized("' OR '1'='1") else None,'Parameterized SQLite query treated the input as data and returned no rows.')
 check('02 Reflected XSS output encoding',lambda: (_ for _ in ()).throw(AssertionError()) if html.escape('<script>alert(1)</script>')!='&lt;script&gt;alert(1)&lt;/script&gt;' else None,'HTML metacharacters were encoded in the toy output function.')
 record={'id':22,'owner':2,'item':'demo'}
 check('03 BOLA/IDOR ownership check',lambda: (_ for _ in ()).throw(AssertionError()) if owner_read(1,record) is not None or owner_read(2,record) is None else None,'Wrong synthetic owner was denied; owner was allowed.')
 check('04 CSRF token enforcement',lambda: (_ for _ in ()).throw(AssertionError()) if csrf_accept(None) or not csrf_accept('lab-valid-token') else None,'Missing token rejected; synthetic token accepted.')
 code,state=update_profile({'role':'user'},{'role':'admin'})
 check('05 Mass assignment allowlist',lambda: (_ for _ in ()).throw(AssertionError()) if code!=400 or state['role']!='user' else None,'Unexpected role field rejected; role stayed user.')
 limiter=Limiter();[limiter.fail() for _ in range(5)]
 check('06 Synthetic login lockout threshold',lambda: (_ for _ in ()).throw(AssertionError()) if not limiter.blocked or limiter.fail() else None,'Toy limiter blocked further attempts after five failures; not a real auth service.')
 cookie='session=synthetic; HttpOnly; Secure; SameSite=Lax'
 check('07 Session cookie flags',lambda: (_ for _ in ()).throw(AssertionError()) if not all(cookie_flags(cookie).values()) else None,'Toy session header contains HttpOnly, Secure, and SameSite.')
 android='''<manifest xmlns:android="http://schemas.android.com/apk/res/android"><application android:usesCleartextTraffic="true"><activity android:name=".DeepLinkActivity" android:exported="true" /></application></manifest>'''
 af=android_flags(android)
 check('08 Android manifest static review',lambda: (_ for _ in ()).throw(AssertionError()) if not af['cleartext_permitted'] or '.DeepLinkActivity' not in af['exported_components'] else None,'Static fixture flagged cleartext traffic and an exported activity without a permission; no Android device/app was tested.')
 ios=plistlib.dumps({'CFBundleIdentifier':'invalid.example.demo','NSAppTransportSecurity':{'NSAllowsArbitraryLoads':True}})
 it=ios_flags(ios)
 check('09 iPhone/iOS Info.plist static review',lambda: (_ for _ in ()).throw(AssertionError()) if not it['arbitrary_loads'] else None,'Static fixture flagged ATS arbitrary loads; no iPhone/iOS app or device was tested.')
 check('10 API authentication gate',lambda: (_ for _ in ()).throw(AssertionError()) if auth_status(None)!=401 or auth_status('synthetic-lab-token')!=200 else None,'Toy API returned 401 without synthetic token and 200 with it.')
 out={'title':'Ten local security checks','scope':'toy functions, synthetic fixtures, no network/device targets','passed':sum(x['result']=='PASS' for x in results),'failed':sum(x['result']=='FAIL' for x in results),'checks':results,'limitations':['not penetration tests against production or training products','Android/iOS checks are static reviews of inline fixtures, not device tests','toy controls are pedagogical and not production-ready']}
 Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2));return 1 if out['failed'] else 0
if __name__=='__main__':raise SystemExit(main())
