<!-- تعليق عربي: مسودة تعليمية؛ راجع الصلاحيات وخطة مؤسستك قبل تطبيق أي إجراء. -->
# Ransomware Response Playbook (Draft)

**Status:** Draft; tabletop exercise not performed.  
**Reference basis:** NIST SP 800-61 Rev. 3, final (April 2025), incident response integrated with CSF 2.0 risk management.

## Trigger and triage
- Validate the alert with endpoint, identity, and backup telemetry; record timestamps and timezone.
- Identify affected hosts, users, business services, encryption indicators, and possible data theft; separate confirmed facts from hypotheses.
- Assign an incident lead and severity using the organization's approved policy.

## Containment decision
- Escalate to incident leadership, IT operations, legal/privacy, and business continuity contacts.
- Isolate affected endpoints using approved EDR/network procedures when authorized; avoid broad shutdowns without considering safety and evidence impact.
- Protect backup systems and administrative access; preserve logs and volatile evidence according to policy.
- Do not negotiate, pay, wipe, or restore without designated executive/legal authority and a documented decision.

## Eradication and recovery
- Determine entry path and scope; remove persistence and close exploited weaknesses before reconnecting systems.
- Restore from verified clean backups in a prioritized order; rotate exposed credentials and validate system integrity.
- Monitor restored assets for recurrence and verify business owner acceptance.

## Closure and improvement
- Preserve evidence and decision records; notify required parties according to policy and law.
- Document root cause confidence, impact, recovery decisions, lessons, and owners/dates for corrective actions.

## Tabletop prompts
Who can authorize isolation? How are backups protected? What evidence is retained? What is the recovery priority? What communications are approved?
