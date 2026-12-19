<!-- تعليق عربي: املأ النتائج بعد تنفيذ اللاب الحقيقي فقط، ولا ترفع أسرارًا أو بيانات خام حساسة. -->
# Threat Intelligence Report

**Status:** Planned  
**Project type:** Authorized training / defensive analysis

## Objective
Summarize a public campaign from attributable sources and map verified TTPs.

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
1. Choose a campaign and collect at least two reputable reports.
2. Record collection/publication dates; distinguish source claims from analysis.
3. Map behaviors to ATT&CK IDs after checking definitions.
4. Record IOC source, date, confidence, and context; defang indicators.

## Evidence and Deliverables
Report, sources, TTP table, defanged IOCs, and detection opportunities.
- Evidence: [Add sanitized evidence after performing the work]
- Screenshots: [Add labeled, redacted screenshots]

## Results
- Observed facts: [Evidence from your actual run]
- Interpretation: [Separate confirmed findings from hypotheses]
- Limitations: [What was not tested or what data was missing]

## Remediation / Defensive Lessons
[Describe the concrete fix or defensive action and how you would verify it.]

## Safety Boundary
Do not publish active links or overstate attribution.

## Reproduction Notes
[Explain setup, commands/queries, versions, and cleanup steps. Redact secrets.]

## Completed public-source brief

See `report.md` for a dated APT29 brief based on MITRE ATT&CK and CISA sources. It separates sourced behavior from analyst inference, omits operational IOCs, and does not claim independent attribution or tested detection coverage.
