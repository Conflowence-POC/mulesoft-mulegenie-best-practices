# Static preflight
The six versioned rules in [rules.json](rules.json) are implemented by the Python checker. The catalog maps each rule to a practice and a control. Rule metadata is descriptive; modifying it does not change the detector. Product enforcement requires a separate trusted integration.

Exit codes: 0 no findings, 1 findings (block), 2 invalid/empty/unreadable inputs or unsupported XML. Errors take precedence. JSON is machine-readable and excludes offending values. Paths are relative; they may be sensitive in private projects. XML only, including POMs; no network or file execution, no symlink traversal; UTF-8 only, DTDs rejected, per-file size cap. No comprehensive semantic analysis. False positives require code review; no automatic exemptions in this release.

Recommended product adapter: stage generated artifacts in an immutable bounded snapshot; run checker in isolated worker; attest input digest, rules version, decision, actor and job; block promotion if errors or findings; re-check exact bytes before export/build/deploy. Use separate pre-model and tool/egress approval policies. Never rely on model prompts to enforce permissions.
