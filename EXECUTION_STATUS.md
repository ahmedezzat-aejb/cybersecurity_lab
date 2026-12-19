# Lab Execution Status

<!-- تعليق عربي: حالات Partial تعني تجربة محلية/اصطناعية فقط، وليست لابًا كاملاً أو نتيجة على هدف حقيقي. -->

Updated: 2026-12-20  
Host checked: Windows, Python 3.14, VMware Workstation.  
Outbound downloads from this environment are blocked.

## Project matrix

| Track | Project | Current status | Verified work / blocker |
|---|---|---|---|
| Pentest | 01 Recon & Scanning | Partial local simulation | Loopback HTTP checks saved. No VulnHub, Nmap, Gobuster, or Nikto. |
| Pentest | 02 OWASP web | Partial toy lab | SQLi/XSS/IDOR/CSRF concepts compared in an in-memory Python app; not DVWA/Juice Shop. |
| Pentest | 03 Burp walkthrough | Partial analogy | Local request replay only; Burp Suite/Intruder not used. |
| Pentest | 04 Linux privilege escalation | Not run | Kali VM exists but is not a vulnerable target; no safe Linux target booted. |
| Pentest | 05 Windows privilege escalation | Not run | No Windows target VM available. |
| Pentest | 06 Active Directory | Not run | No isolated AD domain or authorization lab. |
| Pentest | 07 Password attacks | Partial defensive demo | One ephemeral synthetic secret; hash cost comparison only, no cracking or Hashcat. |
| Pentest | 08 Wi-Fi lab | Not run | No explicitly authorized test router/adapter or isolated wireless lab. |
| Pentest | 09 API pentest | Partial mock API | Loopback mock showed BOLA/mass-assignment patterns; not crAPI/VAmPI. |
| Pentest | 10 Full report | Limited toy report | Report consolidates local toy findings; no real target, no CVSS score. |
| SOC | 01 Home SIEM | Not run | No SIEM installed and no Windows/Linux agents collecting lab logs. |
| SOC | 02 Detection rules | Draft/partial | Ten experimental `.yml` drafts and synthetic event matching. No Sigma validator/backend; rules are not claimed validated. |
| SOC | 03 Phishing analysis | Synthetic exercise | Invented headers parsed locally; no real message, VirusTotal, or URLScan. |
| SOC | 04 Malware triage | Not run | No safe public sandbox report/authorized sample supplied; no malware executed. |
| SOC | 05 Packet analysis | Not run | No licensed training PCAP supplied; no Wireshark/TShark installed. |
| SOC | 06 IR playbooks | Not completed | Needs current authoritative references and a reviewed playbook deliverable. |
| SOC | 07 ATT&CK mapping | Not run | No Atomic Red Team/lab telemetry; no tests executed. |
| SOC | 08 Threat hunting | Synthetic exercise | One matching event from synthetic fixtures; no Sysmon/SIEM data. |
| SOC | 09 Threat intel report | Not completed | Needs sourced research and dated citations; no campaign report prepared in this run. |
| SOC | 10 Incident investigation | Synthetic tabletop | Four invented events sorted; not Boss of the SOC data and no root cause established. |

## Local evidence and reproduction

- Pentest 01: `pentest/01-recon-scanning/evidence/local-loopback-results.json`
- Pentest 02: `pentest/02-owasp-top-10/local_lab/run_toy_web_lab.py` and `results.json`
- Pentest 03: `pentest/03-burp-walkthrough/local_lab/`
- Pentest 07: `pentest/07-password-attacks/local_lab/`
- Pentest 09: `pentest/09-api-pentest/local_lab/`
- Pentest 10: `pentest/10-full-pentest-report/report.md`
- SOC 02: `soc/02-detection-rules/rules/` and synthetic review results
- SOC 03: `soc/03-phishing-analysis/local_lab/`
- SOC 08: `soc/08-threat-hunting/local_lab/`
- SOC 10: `soc/10-incident-investigation/local_lab/`

Run included Python scripts with `python path/to/script.py`. They use synthetic data or loopback-only servers and should not be described as testing an external target.

## VM observations and safety

VMware Workstation has a Kali Linux 2026.2 VM configured for 4 GB RAM and NAT. `vmrun list` showed no running VM. Its directory had lock/suspend/dump artifacts; the desktop screenshot showed 86% RAM use and very little free space on C:. The Kali VM was not started or changed. Kali is an analyst environment, not a vulnerable target. No separate target VM was located in the searched paths.

## What is needed for full portfolio claims

An intentionally vulnerable target VM and private host-only/custom VMnet; enough host RAM/disk; a supported, stable VM state/snapshot; permitted training datasets; installed/verified analysis tools; and, for Wi-Fi/AD, dedicated authorized lab assets. Mark a project Complete only after running the named lab, preserving sanitized evidence, applying/remediating where relevant, and documenting retest.
| SOC 06: IR playbooks | Draft deliverable | Three draft playbooks written from NIST SP 800-61 Rev. 3 reference. No tabletop exercise or organization-specific review. | `soc/06-incident-response-playbooks/playbooks/` |
| SOC 09: Threat intelligence | Public-source report | Dated APT29 brief with ATT&CK mappings, detection opportunities, source links, and explicit attribution/IOC limitations. No IOC interaction or independent attribution. | `soc/09-threat-intel-report/report.md` |
