# Lab Execution Status

<!-- تعليق عربي: كلمة Simulation تعني بيانات/نظامًا اصطناعيًا، لا تعتبره نتيجة هدف حقيقي. -->

Updated: 2026-12-20. Host: Windows, Python 3.14, VMware Workstation. Outbound downloads blocked in this execution environment.

## All 20 projects

| Track | # | Project | Status | What is actually evidenced / limitation |
|---|---:|---|---|---|
| Pentest | 01 | Recon & Scanning | Simulation | Local loopback HTTP checks; no VulnHub, Nmap, Gobuster, or Nikto. |
| Pentest | 02 | OWASP Web | Toy simulation | SQLi/XSS/IDOR/CSRF concepts on in-memory Python toy app; not DVWA/Juice Shop. |
| Pentest | 03 | Burp Walkthrough | Analogy only | Local request replay; Burp Suite/Intruder not used. |
| Pentest | 04 | Linux Privilege Escalation | Fixture analysis | Synthetic permissions flagged; no Linux filesystem inspected or escalation performed. |
| Pentest | 05 | Windows Privilege Escalation | Fixture analysis | Synthetic service metadata flagged; no Windows service inspected or escalation performed. |
| Pentest | 06 | Active Directory Lab | Graph simulation | Fictional privilege relationship path; no domain/BloodHound data. |
| Pentest | 07 | Password Attacks | Defensive demo | One ephemeral random secret; hash-cost timing only; no cracking/Hashcat. |
| Pentest | 08 | Wi-Fi Security | Config simulation | Fictional router settings reviewed; no router, adapter, handshake, or network touched. |
| Pentest | 09 | API Pentest | Mock API simulation | BOLA/mass assignment pattern shown on loopback fictional API; not crAPI/VAmPI. |
| Pentest | 10 | Full Pentest Report | Limited toy report | Consolidates local toy behavior; no real target, no CVSS score. |
| SOC | 01 | Home SIEM | Offline mini-parser | Four synthetic records created two toy alerts; no Wazuh/Splunk/Elastic or host agents. |
| SOC | 02 | Detection Rules | Draft/fixture match | Ten experimental YAML drafts and synthetic event matching; no Sigma validator/SIEM, syntax not certified. |
| SOC | 03 | Phishing Analysis | Synthetic email | Invented headers parsed; no real email or VirusTotal/URLScan lookup. |
| SOC | 04 | Malware Triage | Mock report | Invented observations only; no malware sample or real sandbox report analyzed. |
| SOC | 05 | Packet Analysis | Synthetic PCAP | One locally generated DNS packet parsed; not external PCAP/Wireshark. Raw PCAP intentionally ignored by Git. |
| SOC | 06 | IR Playbooks | Draft deliverable | Three draft playbooks reference NIST SP 800-61 Rev. 3; no tabletop/organizational review. |
| SOC | 07 | ATT&CK Mapping | Planning worksheet | Three synthetic scenarios mapped to candidate IDs; tests explicitly not executed. |
| SOC | 08 | Threat Hunting | Synthetic hunt | One match in synthetic fixtures; no Sysmon/SIEM telemetry. |
| SOC | 09 | Threat Intel | Public-source brief | Dated APT29 report with MITRE/CISA references; no independent attribution or IOC interaction. |
| SOC | 10 | Incident Investigation | Synthetic tabletop | Four invented events sorted; not BOTS; no root cause established. |

## Evidence locations

- Pentest 01-03, 07, 09-10: their project folders; see each README and `local_lab/` or `evidence/`.
- Pentest 04-06, 08: `simulation/` directories under each project.
- SOC 01-05, 07-08, 10: `simulation/` or `local_lab/` directories under each project.
- SOC 02 rule drafts: `soc/02-detection-rules/rules/`.
- SOC 06 playbooks: `soc/06-incident-response-playbooks/playbooks/`.
- SOC 09 report: `soc/09-threat-intel-report/report.md`.
- VMware/Kali status and safe setup plan: `lab-setup/README.md`.

## VMware/Kali assessment

VMware Workstation is installed. Kali Linux 2026.2 VM is configured for 4 GB RAM and NAT; `vmrun list` reported no running VM. Its folder contained `.lck`, `.vmss`, `.vmem` (4 GB), and a dump file. Latest desktop screenshot showed 86% RAM use; C: had about 1 GB free. The Kali VM was not started or changed, its state files were not deleted, and the NAT network was not used for scanning. No separate target VM was found.

## Real lab requirements

To upgrade simulations into real lab results: recover the Kali VM safely through VMware UI after backup/state review; free host disk/RAM; create/confirm a separate intentionally vulnerable target; use a private host-only/custom VMnet (not bridged, and do not scan through NAT); take powered-off snapshots; verify scope and guest addresses; then install/validate tools and record genuine outputs. AD, Wi-Fi, malware, BOTS, and SIEM work additionally need dedicated authorized assets/data. Mark a project Complete only after actual execution, sanitized evidence, remediation or analysis, and retest.

## Additional local checks

security-tests/ten-local-security-checks/run_checks.py completed with 10 passed and 0 failed against toy functions and inline mobile configuration fixtures. Android/iOS checks were static-only; no devices or apps were tested.


## AI security and banking defense projects

Six project briefs were added under `ai-security/` and `bank-ai-defense/`. They are planned local mock/tabletop projects; no ChatGPT, Claude, Gemini, bank, payment system, customer data, or third-party endpoint was accessed.

## Additional 20 project ideas
Twenty additional project folders and one synthetic runner were added under dditional-projects/. The runner reports local fixture checks only; it did not access cloud providers, banks, Kubernetes, mobile devices, or external TLS services.

