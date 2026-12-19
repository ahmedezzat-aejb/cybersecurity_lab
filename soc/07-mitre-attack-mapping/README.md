<!-- تعليق عربي: املأ النتائج بعد تنفيذ اللاب الحقيقي فقط، ولا ترفع أسرارًا أو بيانات خام حساسة. -->
# MITRE ATT&CK Detection Coverage

**Status:** Planned  
**Project type:** Authorized training / defensive analysis

## Objective
Measure detection of a small safe set of authorized tests or simulations.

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
1. Review test prerequisites and side effects; use a disposable VM snapshot.
2. Select three to five safe tests and document technique ID, telemetry, and rollback.
3. Run only in the lab and record SIEM telemetry and alerts.
4. Retest after tuning; distinguish tested, detected, missed, and untested.

## Evidence and Deliverables
Test plan, results.csv, coverage matrix, ATT&CK references, and chart.
- Evidence: [Add sanitized evidence after performing the work]
- Screenshots: [Add labeled, redacted screenshots]

## Results
- Observed facts: [Evidence from your actual run]
- Interpretation: [Separate confirmed findings from hypotheses]
- Limitations: [What was not tested or what data was missing]

## Remediation / Defensive Lessons
[Describe the concrete fix or defensive action and how you would verify it.]

## Safety Boundary
Avoid destructive tests and never run on production/public systems.

## Reproduction Notes
[Explain setup, commands/queries, versions, and cleanup steps. Redact secrets.]

## Simulated Coverage Worksheet

<!-- تعليق عربي: الخريطة توضح سيناريوهات افتراضية؛ لم يتم تشغيل Atomic Red Team أو إثبات coverage. -->
`simulation/coverage.csv` maps three synthetic scenarios to candidate ATT&CK IDs and explicitly marks each test as not executed. This is a planning worksheet, not measured detection coverage.
