<!-- تعليق عربي: لا تفتح الرابط أو المرفق؛ اتبع إجراءات المؤسسة واحفظ الرسالة الأصلية بطريقة آمنة. -->
# Phishing Response Playbook (Draft)

**Status:** Draft; tabletop exercise not performed.  
**Reference basis:** NIST SP 800-61 Rev. 3 final (April 2025).

## Triage
- Obtain the original message through approved reporting channels; preserve headers and delivery metadata.
- Assess authentication results, sender/reply-to alignment, URLs (defanged in notes), attachments, recipients, and whether anyone interacted.
- Treat reputation-tool results as signals; do not upload private messages or attachments to external services without authorization.

## Containment
- Search mail telemetry for matching message IDs, sender, subject, and URLs; identify recipients and interaction evidence.
- Use approved mail controls to quarantine/remove copies and block confirmed indicators; preserve a copy for evidence.
- If credentials were entered, escalate to the account-compromise procedure; if a file ran, escalate to malware triage.

## Recovery and communication
- Reset/revoke credentials and sessions only under the identity team's approved process.
- Notify affected users with clear instructions and a safe reporting route; avoid exposing recipients to each other.
- Record evidence, scope, decision owner, and unresolved questions.

## Tabletop prompts
Can responders retrieve original headers? Who approves message purge? How are user interactions found? What is the handoff threshold to account/endpoint response?
