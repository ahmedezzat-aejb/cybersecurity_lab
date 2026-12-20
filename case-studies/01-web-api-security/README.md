<!-- تعليق عربي: دراسة الحالة تعتمد على محاكاة محلية وبيانات وهمية. -->
# Case Study 1 — Web and API Security

Scope: in-memory Python/SQLite toy controls and synthetic accounts only. No public target, real user, persistent database, or external traffic.

## Method
Run `python security-tests/ten-local-security-checks/run_checks.py` from repository root; inspect its `results.json`. The earlier OWASP toy exercise is under `pentest/02-owasp-top-10/local_lab/`.

## Observed
The local suite reported 10 passed and 0 failed. The OWASP demo compared a weak SQL query with a parameterized query, tested owner authorization, HTML encoding, CSRF token handling, and mass-assignment allowlisting.

## Lessons and remediation
Use parameterized SQL; authorize every object from server-side identity; encode output for its HTML context; use framework CSRF defenses for cookie-authenticated changes; allowlist writable fields; protect session cookies. Repeat the same cases after each fix.

## Limits
No Burp, DVWA, Juice Shop, crAPI, or VAmPI was used. This is a learning case, not a real penetration-test report.
