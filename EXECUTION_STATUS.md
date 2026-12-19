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

| Pentest 03: Burp walkthrough | Partial local analogy | Replayed two requests to a loopback toy service; status changed 200 to 404. Burp Suite was not used and this is not an authorization finding. | `pentest/03-burp-walkthrough/local_lab/results.json` |
| Pentest 07: Password security | Partial local comparison | Generated one ephemeral random secret; observed SHA-256 0.000224 s and PBKDF2-HMAC-SHA256 at 200,000 rounds 0.185038 s in one run. Not cracking; timings vary. | `pentest/07-password-attacks/local_lab/results.json` |
| SOC 08: Threat hunting | Partial synthetic hunt | One matching synthetic Office-to-PowerShell event from three fixtures. No Sysmon or SIEM data. | `soc/08-threat-hunting/local_lab/results.json` |
| SOC 10: Incident investigation | Synthetic tabletop only | Sorted four invented UTC events into a timeline. Not BOTS data; no root cause established. | `soc/10-incident-investigation/local_lab/results.json` |
| SOC 03: Phishing analysis | Synthetic parser exercise | Parsed invented headers; observed SPF fail, no DKIM, DMARC fail, and defanged example.invalid URL. No real message or reputation service was used. | `soc/03-phishing-analysis/local_lab/results.json` |

## Environment constraints

Read-only inspection found VMware Workstation and one Kali VM configured for 4 GB RAM with NAT. It was not started: the desktop indicated high memory use/very low C: free space, and the VM directory contained lock/suspend/dump artifacts. A separate vulnerable target VM was not found. No third-party software was downloaded because outbound HTTPS connections are blocked in this environment.

## Remaining projects requiring real lab assets/tools

Pentest 04-06, 08-10 and SOC 01, 04-07, 09 remain unexecuted as real labs. Pentest 01, 02, 03, 07, 09 and SOC 02, 03, 08, 10 have only the explicitly labeled local/synthetic work described above. No project should be marked complete based on these limited demonstrations.
