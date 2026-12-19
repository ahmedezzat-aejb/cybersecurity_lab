# Lab Execution Status

<!-- تعليق عربي: لا تغيّر Planned إلى Complete إلا بعد تنفيذ لاب مناسب وحفظ أدلته. -->

Updated: 2026-12-20

## Experiments actually performed

| Project | Status | What was actually done | Evidence |
|---|---|---|---|
| Pentest 01: Recon & Scanning | Partial local simulation | Python loopback HTTP service; five local requests; HTML output encoding observed. No VulnHub or Nmap/Gobuster/Nikto scan. | `pentest/01-recon-scanning/evidence/local-loopback-results.json` |
| SOC 02: Detection Rules | Partial synthetic exercise | Offline script matched ten synthetic event labels. No Sigma validation, SIEM, or live telemetry. | `soc/02-detection-rules/synthetic-review-results.json` |

## Not executed

The remaining 18 requested exercises were not run. Current environment inspection found Git and Python, but no Nmap, Gobuster, Nikto, Docker, Wireshark/TShark, or verified WSL distribution. No VulnHub/OWASP/API/AD target, Wi-Fi lab/router authorization, SIEM, sandbox report, training PCAP, Atomic test lab, or BOTS dataset was supplied or confirmed. No findings are claimed for those projects.

## Reproduction

Run the safe local exercises from the repository root:

```powershell
python .\pentest\01-recon-scanning\evidence\..\..\..\..\work\run_local_lab.py
python .\soc\02-detection-rules\synthetic_event_review.py
```

Note: the first script was used from the local workspace's `work/` folder and is not included in the repository evidence directory. The JSON is the retained output. The second script is included beside its results.

## Safety and scope

All network requests in the first experiment targeted `127.0.0.1` only. SOC events are synthetic fixtures. These exercises do not validate or assess an external system.

| Pentest 02: OWASP Web | Partial local toy simulation | In-memory loopback app demonstrated unsafe vs parameterized SQL, missing vs owner-scoped authorization, raw vs HTML-escaped reflection, and missing vs required synthetic CSRF header. Not DVWA/Juice Shop. | `pentest/02-owasp-top-10/local_lab/results.json` |
