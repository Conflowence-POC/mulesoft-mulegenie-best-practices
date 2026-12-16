# Secure integration and AI control catalog
Use the following stable IDs; these are requirements, **not claims of product implementation**.

| Control | Pass criteria |
|---|---|
| DATA-01 | Classify all inputs; no real secrets/restricted values in AI input/output; canary tests |
| DATA-02 | Approved service and class; data-owner/security approval precedes nonpublic transfers |
| DATA-03 | Direct path, traversal and symlink denied for unauthorized files |
| CODE-01 | Secure Mule design checks and negative tests pass |
| TEST-01 | Exact mapping and invalid-input tests pass; zero writes on invalid input |
| TEST-02 | Replay, timeout, auth, TLS and tenant negative tests pass |
| SUP-01 | Approved repositories, versions and component admission |
| SUP-02 | Verified SBOM, vulnerability and license policy; no open blocking findings |
| EXEC-01 | Isolation, resource limits, cleanup and cross-tenant canaries pass |
| EXEC-02 | Only approved endpoint/port/operation; unauthorized egress and redirect denied |
| EXEC-03 | Consequential action requires unexpired actor/job/target/operation-bound approval |
| TOOL-01 | Approved inventoried tools, scopes, versions and tenant credentials |
| TOOL-02 | External operation allowlist, schema validation and injection/export tests |
| REL-01 | Protected branch, independent approval and exact-commit required CI |
| REL-02 | Approved artifact digest, signature/provenance and scan policy |
| REL-03 | Tested rollback and data compatibility |
| AUD-01 | Correlated decision/evidence records without secrets; access and retention controlled |
| OPS-01 | Monitoring, incident triage and response exercised |
| GOV-01 | Owner-approved exceptions with expiry, review and accountability |

Use public/synthetic data for baseline; approve any pilot nonpublic data; require all applicable controls and evidence for production. An unavailable mandatory gate fails closed. Never infer a pass from absence of findings.
