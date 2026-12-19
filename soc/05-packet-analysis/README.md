<!-- تعليق عربي: املأ النتائج بعد تنفيذ اللاب الحقيقي فقط، ولا ترفع أسرارًا أو بيانات خام حساسة. -->
# Network Packet Analysis

**Status:** Planned  
**Project type:** Authorized training / defensive analysis

## Objective
Build a defensible incident timeline from a licensed training PCAP.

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
1. Choose a public training PCAP and review its terms; store raw capture outside Git.
2. Record source and local hash; inspect conversations, DNS, HTTP and TLS metadata in Wireshark.
3. Build a timestamped timeline and defanged indicators with frame references.
4. State when encrypted content is unavailable.

## Evidence and Deliverables
Case summary, timeline.csv, defanged IOCs, filters, and screenshots.
- Evidence: [Add sanitized evidence after performing the work]
- Screenshots: [Add labeled, redacted screenshots]

## Results
- Observed facts: [Evidence from your actual run]
- Interpretation: [Separate confirmed findings from hypotheses]
- Limitations: [What was not tested or what data was missing]

## Remediation / Defensive Lessons
[Describe the concrete fix or defensive action and how you would verify it.]

## Safety Boundary
Do not upload PCAPs or reconnect to sample infrastructure.

## Reproduction Notes
[Explain setup, commands/queries, versions, and cleanup steps. Redact secrets.]

## Generated Synthetic DNS PCAP

<!-- تعليق عربي: الملف يُولد محليًا ولا يرسل أي حزم؛ ملف PCAP مستثنى من Git عمدًا. -->
Run `simulation/generate_and_parse_synthetic_pcap.py` to generate one harmless DNS query packet using documentation-reserved addresses and parse it with Python stdlib. The capture is ignored by `.gitignore`; `simulation/results.json` records its parsed fields/hash. This is not a malware-traffic-analysis.net sample or Wireshark analysis.
