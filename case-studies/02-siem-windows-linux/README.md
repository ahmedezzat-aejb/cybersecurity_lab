<!-- تعليق عربي: أعداد أحداث Windows فقط؛ لا أسماء مستخدمين أو نصوص سجلات. Linux fixture اصطناعي. -->
# Case Study 2 — SIEM Triage on Windows and Linux Events

Read-only aggregate counts from the local Windows System event log for the last seven days are in `windows-system-event-counts.json`; only Event ID counts were retained. Linux auth examples are synthetic because WSL access was denied and Kali was not started.

Method: query System event severity levels 1–3, cap at 1,000 records, group by Event ID, and retain only the 12 most common IDs. A System event count is not proof of compromise. Interpret the provider/message locally before triage.

Limits: no SIEM was installed, no agents were configured, and no raw event text was exported. Next, in a disposable Windows/Linux lab, generate benign events, verify ingestion/time, tune one detection, and retest.
