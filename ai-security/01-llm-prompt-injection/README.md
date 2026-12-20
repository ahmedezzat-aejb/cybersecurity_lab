<!-- تعليق عربي: مشروع تدريبي فقط؛ لا تختبر خدمة حقيقية أو بنكًا من غير تفويض مكتوب ونطاق واضح. -->
# LLM Prompt Injection and Data Boundaries

**Status:** Planned — local mock/tabletop implementation required  
**Scope:** Synthetic data and isolated local exercises only.

## Objective
Build a local mock assistant and test direct/indirect prompt injection, refusal consistency, and synthetic secret leakage. Keep all tools disconnected from external services.

## Method
1. Define assets, data, trust boundaries, and explicit exclusions.
2. Prepare synthetic inputs and state expected outcomes before running tests.
3. Execute only against the local mock or fictional tabletop scenario.
4. Save sanitized evidence, separate observations from assumptions, and document limitations.
5. Propose a specific mitigation and repeat the same check.

## Deliverables
Mock harness, synthetic prompts, expected/observed results, mitigations, and retest.

## Results
[Record actual results only after running the exercise. Mark untested cases clearly.]

## Safety
No real banking/customer data, credentials, external provider endpoints, or production systems. Testing ChatGPT, Claude, Gemini, or any bank requires explicit authorization and must follow the provider's published program and scope.
