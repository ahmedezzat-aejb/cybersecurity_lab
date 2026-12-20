<!-- تعليق عربي: محاكاة ببيانات وهمية؛ لا تشغّل تصعيد صلاحيات إلا على VM تملكها ومعزولة. -->
# Linux Authentication Log Hunting

**Status:** Synthetic review completed; real Linux lab pending.

## Method
Run python ..\run_linux_reviews.py and inspect ../results.json. The fixture covers SSH settings, sudo/SUID review, authentication log patterns, cron permissions, or a hypothetical privilege path.

## Limits
No Linux VM or filesystem was inspected. No exploit payload or privilege escalation was executed. These checks are learning fixtures, not findings against Kali or another host.

## To complete in a real lab
Boot a disposable Linux VM on a private host-only network, snapshot it, record distro/version and scope, collect sanitized native evidence, remediate a confirmed issue, and retest. Never scan outside the authorized lab.
