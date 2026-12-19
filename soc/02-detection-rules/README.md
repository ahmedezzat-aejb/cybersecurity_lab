<!-- تعليق عربي: املأ النتائج بعد تنفيذ اللاب الحقيقي فقط، ولا ترفع أسرارًا أو بيانات خام حساسة. -->
# Ten Sigma Detection Rules

**Status:** Planned  
**Project type:** Authorized training / defensive analysis

## Objective
Write ten focused Sigma rules with documented data requirements, validation, and false positives.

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
1. Cover behaviors such as repeated failures, admin changes, unusual PowerShell, new services/tasks, logging changes, SSH failures, and new local users.
2. Specify log source, required fields, severity rationale, exclusions, and validated ATT&CK mapping.
3. Validate syntax and test with benign synthetic events.
4. Record expected/observed behavior and known gaps.

## Evidence and Deliverables
rules/*.yml, synthetic test events, coverage.csv, and README.
- Evidence: [Add sanitized evidence after performing the work]
- Screenshots: [Add labeled, redacted screenshots]

## Results
- Observed facts: [Evidence from your actual run]
- Interpretation: [Separate confirmed findings from hypotheses]
- Limitations: [What was not tested or what data was missing]

## Remediation / Defensive Lessons
[Describe the concrete fix or defensive action and how you would verify it.]

## Safety Boundary
Avoid destructive activity and live malware.

## Reproduction Notes
[Explain setup, commands/queries, versions, and cleanup steps. Redact secrets.]
