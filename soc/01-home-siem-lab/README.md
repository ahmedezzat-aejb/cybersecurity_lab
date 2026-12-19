<!-- تعليق عربي: املأ النتائج بعد تنفيذ اللاب الحقيقي فقط، ولا ترفع أسرارًا أو بيانات خام حساسة. -->
# Home SIEM Lab

**Status:** Planned  
**Project type:** Authorized training / defensive analysis

## Objective
Collect and search Windows and Linux lab events in Wazuh, Splunk Free, or Elastic.

## Authorization and Scope
- Target/data: [Training target and version]
- Authorization: [Owned lab / explicit training authorization]
- Out of scope: Public systems, third-party accounts, real user data
- Date and timezone: [YYYY-MM-DD, timezone]

## Lab Environment
- Host OS: [Version]
- Target or dataset: [Version/source]
- Network mode: [Isolated host-only / local container network / offline dataset]
- Tools and versions: [Only tools actually used]

## Procedure
1. Choose a SIEM and record official version and requirements.
2. Create isolated Windows/Linux VMs and configure agents and event sources.
3. Verify event arrival and a benign failed login by a lab account.
4. Document blind spots and sanitize hostnames and IPs.

## Evidence and Deliverables
Architecture diagram, installation notes, data sources, validation, and screenshots.
- Evidence: [Add sanitized evidence after performing the work]
- Screenshots: [Add labeled, redacted screenshots]

## Results
- Observed facts: [Evidence from your actual run]
- Interpretation: [Separate confirmed findings from hypotheses]
- Limitations: [What was not tested or what data was missing]

## Remediation / Defensive Lessons
[Describe the concrete fix or defensive action and how you would verify it.]

## Safety Boundary
Use synthetic events and lab hosts; redact personal and network details.

## Reproduction Notes
[Explain setup, commands/queries, versions, and cleanup steps. Redact secrets.]

## Offline Mini-SIEM Demonstration

<!-- تعليق عربي: سكربت محلي مع أحداث وهمية، وليس Wazuh/Splunk/Elastic أو سجلات أجهزتك. -->
`simulation/mini_siem.py` ingested four synthetic Windows/Linux event records and emitted two toy alerts: repeated failed login and new local user. No agents, host logs, or SIEM platform were used.
