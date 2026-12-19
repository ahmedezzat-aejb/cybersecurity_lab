# Ten Local Security Checks

<!-- تعليق عربي: الاختبارات على كود وملفات وهمية محلية فقط؛ ليست اختبار اختراق لجهاز أو تطبيق حقيقي. -->

Ran on 2026-12-20 with Python 3.14. Reproduce with:

```powershell
python .\security-tests\ten-local-security-checks\run_checks.py
```

Result: **10 passed, 0 failed**. Machine-readable output is `results.json`.

| # | Check | Result | Scope |
|---:|---|---|---|
| 1 | SQL injection resistance | PASS | Parameterized SQLite query with synthetic input |
| 2 | Reflected XSS output encoding | PASS | Python HTML escaping function |
| 3 | BOLA/IDOR ownership check | PASS | Synthetic records and owner guard |
| 4 | CSRF token enforcement | PASS | Toy token-check function |
| 5 | Mass assignment allowlist | PASS | Synthetic profile update function |
| 6 | Login lockout threshold | PASS | In-memory counter; no login service |
| 7 | Session cookie flags | PASS | Static synthetic header check |
| 8 | Android manifest review | PASS | Inline mock XML flagged cleartext and unprotected exported component |
| 9 | iPhone/iOS configuration review | PASS | Inline mock Info.plist flagged ATS arbitrary loads |
| 10 | API authentication gate | PASS | Toy function returns 401 without synthetic token |

“PASS” means the local checker observed the expected behavior in its fixture. For checks 8 and 9, the expected behavior is detection of an insecure setting in a deliberately unsafe sample manifest/plist. No iPhone, Android phone, APK, IPA, real API, Wi-Fi, or external host was accessed. These results do not imply that any actual app or device is secure or vulnerable.
