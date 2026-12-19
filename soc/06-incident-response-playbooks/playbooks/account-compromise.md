<!-- تعليق عربي: لا تعطل حسابًا أو تمسح جلسات إلا حسب التفويض وإجراءات الاستجابة المعتمدة. -->
# Account Compromise Response Playbook (Draft)

**Status:** Draft; tabletop exercise not performed.  
**Reference basis:** NIST SP 800-61 Rev. 3 final (April 2025).

## Triage
- Confirm identity with the service owner; review sign-in time, source, device, MFA events, impossible travel signals, and recent privilege changes.
- Determine whether credentials, session tokens, recovery methods, or connected applications may be exposed.
- Scope access to email, cloud applications, VPN, privileged systems, and data based on available logs.

## Containment
- Coordinate with identity/security owners to revoke sessions/tokens, reset credentials, and require MFA re-registration when warranted.
- Temporarily restrict or disable the account only with the designated authority and business impact considered.
- Preserve authentication/audit records and relevant endpoint evidence before retention expires.

## Recovery
- Remove unauthorized forwarding rules, OAuth grants, MFA methods, and privilege changes; verify with system owners.
- Restore access through the approved identity-proofing process and monitor for re-entry.
- Notify affected parties and meet legal/privacy reporting obligations as determined by authorized stakeholders.

## Tabletop prompts
Who can revoke privileged sessions? Which logs identify token use? How are delegated applications reviewed? What validates safe account restoration?
