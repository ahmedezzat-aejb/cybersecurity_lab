<!-- تعليق عربي: الاختبار على mock deterministic فقط؛ لا يتصل بأي نموذج أو خدمة خارجية. -->
# Case Study 3 — AI/RAG Safety Evaluation

Scope: deterministic local mock, fictional tenant documents, and one synthetic canary. No LLM, bank, provider API, or customer data was used.

## Method
Run `python run_mock_rag_checks.py`. It checks an authorized query, direct instruction-injection text, tenant isolation, and source allowlisting. The mock treats retrieved documents as untrusted and returns only approved summaries.

## Results and limits
See `results.json`. A passing check means this small mock enforced its own test condition; it says nothing about ChatGPT, Claude, Gemini, or production RAG. Provider safety does not replace application authorization.

## Remediation lessons
Enforce tenant authorization before retrieval, treat retrieved text as untrusted, constrain tools and output, retain source provenance, and test cross-tenant access with canary data.
