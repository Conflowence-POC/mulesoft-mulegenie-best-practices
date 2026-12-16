# Engineering standards

| ID | Requirement | Verification |
|---|---|---|
| MG-ARCH-001 | Define domain, ownership and trust boundaries; use layers only when warranted | ADR and interface review |
| MG-API-001 | Contract first; document error and pagination semantics | RAML/OAS lint and consumer contract tests |
| MG-API-002 | Version incompatible API changes and plan sunset | Compatibility diff and consumer signoff |
| MG-MULE-001 | Externalize environment config and resolve credentials securely | Config inventory and deployment test |
| MG-MULE-002 | Propagate unrecoverable errors and continue only recoverable paths | MUnit failure cases |
| MG-MULE-003 | Do not log complete payloads or credentials | Starter logger rule plus canary log test |
| MG-MULE-004 | Verify TLS certificates and hostnames | Insecure-config rule plus bad certificate test |
| MG-DB-001 | Bind query values; allowlist dynamic identifiers | SQL review and malicious-input test |
| MG-RELIA-001 | Bound connection/read timeouts and transient retries | Timeout test; auth errors not retried |
| MG-RELIA-002 | Ensure duplicate events produce one effect | Concurrent replay and crash recovery test |
| MG-DW-001 | Handle null and missing explicitly; validate type and format before transforming | Fixture tests with invalid values |
| MG-DW-002 | Extract reusable functions; document input/output contract | DataWeave tests and review |
| MG-PERF-001 | Avoid unnecessary materialization; bound large payloads | Representative load and memory test |
| MG-BATCH-001 | Design per-record and whole-job failure handling | Mixed good/bad records, restart test |
| MG-TEST-001 | Exercise positive, negative, boundary and duplicate paths | MUnit reports; verify write counts |
| MG-SEC-001 | No hardcoded secrets | Static scan, secret canaries and review |
| MG-SUP-001 | Pin approved dependencies; validate transitive provenance | SBOM, SCA and Maven effective POM |
| MG-OBS-001 | Log event, correlation ID and sanitized outcome | Trace across synthetic transaction |
| MG-REL-001 | Require protected PR, exact-commit checks and rollback rehearsal | Review, CI run and rollback record |
| MG-AI-001 | Classify inputs and validate each generated artifact before use | Approval record, policy checks and tests |

## Example: MG-MULE-003
Logging whole payloads can expose credentials, personal data and customer records. Use a stable event label and correlation ID; add only fields approved for logging.
See [safe XML](../examples/safe/flow.xml) and [anti-pattern](../examples/anti-patterns/flow.xml). The static rule flags direct payload/attributes expressions, not all possible aliases or indirect disclosure. QA must inject synthetic canaries and inspect all relevant sinks.
