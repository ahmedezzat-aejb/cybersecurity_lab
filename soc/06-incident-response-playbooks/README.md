<!-- تعليق عربي: املأ النتائج بعد تنفيذ اللاب الحقيقي فقط، ولا ترفع أسرارًا أو بيانات خام حساسة. -->
# Incident Response Playbooks

**Status:** Planned  
**Project type:** Authorized training / defensive analysis

## Objective
Create ransomware, phishing, and account-compromise playbooks grounded in named NIST guidance.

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
1. Read applicable official NIST guidance; record title, version, date, and URL.
2. Define triggers, roles, triage, approved containment, evidence handling, recovery, communications, closure, and lessons.
3. Add legal, privacy, and leadership escalation points.
4. Run a fictional tabletop and record decision gaps.

## Evidence and Deliverables
Playbooks, decision trees, references, and tabletop exercise.
- Evidence: [Add sanitized evidence after performing the work]
- Screenshots: [Add labeled, redacted screenshots]

## Results
- Observed facts: [Evidence from your actual run]
- Interpretation: [Separate confirmed findings from hypotheses]
- Limitations: [What was not tested or what data was missing]

## Remediation / Defensive Lessons
[Describe the concrete fix or defensive action and how you would verify it.]

## Safety Boundary
Do not imply fictional actions happened in a real organization.

## Reproduction Notes
[Explain setup, commands/queries, versions, and cleanup steps. Redact secrets.]

## Draft deliverables

Three playbook drafts are in `playbooks/`; source references are in `references.md`. They follow the current NIST SP 800-61 Rev. 3 framing but have not been reviewed against an organization's policies or exercised in a tabletop. NIST Rev. 3 final was published in April 2025 and supersedes Rev. 2. See the [official NIST publication](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
