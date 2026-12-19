<!-- تعليق عربي: املأ النتائج بعد تنفيذ اللاب الحقيقي فقط، ولا ترفع أسرارًا أو بيانات خام حساسة. -->
# Incident Investigation with Boss of the SOC Data

**Status:** Planned  
**Project type:** Authorized training / defensive analysis

## Objective
Reconstruct a training incident timeline using repeatable queries against an authorized BOTS dataset.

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
1. Review dataset source and terms; keep raw dataset out of GitHub.
2. Record version, timezone, fields, and scope.
3. Save each query and rationale; build timeline with event references and confidence.
4. State root cause, scope, and containment only where logs support them.

## Evidence and Deliverables
Case brief, timeline, queries, evidence index, root cause, and lessons.
- Evidence: [Add sanitized evidence after performing the work]
- Screenshots: [Add labeled, redacted screenshots]

## Results
- Observed facts: [Evidence from your actual run]
- Interpretation: [Separate confirmed findings from hypotheses]
- Limitations: [What was not tested or what data was missing]

## Remediation / Defensive Lessons
[Describe the concrete fix or defensive action and how you would verify it.]

## Safety Boundary
Do not invent events absent from data or publish raw sensitive records.

## Reproduction Notes
[Explain setup, commands/queries, versions, and cleanup steps. Redact secrets.]

## Synthetic Tabletop Timeline

<!-- تعليق عربي: هذه أحداث مصطنعة للتدرب على ترتيب الخط الزمني وليست بيانات BOTS. -->
Four invented UTC events were sorted into a timeline in `local_lab/results.json`: failed login, successful login, admin-group change, and an endpoint alert. The fixture does not establish compromise or root cause and is not the Boss of the SOC dataset.
