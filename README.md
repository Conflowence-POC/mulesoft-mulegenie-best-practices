# MuleSoft + FlowVyna Integration Engineering Handbook

<img src="assets/flowvyna-logo.png" alt="FlowVyna — enterprise integration engineering" width="720">

A community-oriented handbook for secure, reliable, AI-assisted Mule 4 integration engineering. **FlowVyna** (formerly MuleGenie) is Conflowence's AI-powered enterprise integration engineering product. This handbook is a release candidate, not a product certification. It focuses on Mule 4 today; future integration platforms are roadmap items, not verified support.

FlowVyna is an independent Conflowence product. MuleSoft, Mule and Anypoint are referenced for technical compatibility and educational guidance; no affiliation, endorsement, or certification by Salesforce or MuleSoft is implied.

## Start here

| I want to… | Go to |
|---|---|
| Design or review an integration | [Engineering standards](best-practices/README.md) |
| Choose an integration pattern | [Pattern catalog](integration-patterns/README.md) |
| Use AI responsibly | [Prompt recipes](flowvyna/README.md) |
| Apply role-specific guidance | [Playbooks](playbooks/README.md) |
| Understand security gates | [Control catalog](security/README.md) |
| Run the starter policy checks | [Governance](governance/README.md) |
| Try a migration lab | [Semiconductor lab](labs/semiconductor.md) |
| Plan legacy coexistence | [Modernization](modernization/README.md) |
| Document a review | [Review template](templates/review.md) |

## Try the standalone validator

Python 3.10+; standard library only. No network, Mule runtime, credentials, or AI provider needed.

```sh
python3 -m unittest discover -s tests -v
python3 tools/check.py examples/safe
python3 tools/check.py examples/anti-patterns  # intentional nonzero exit
python3 tools/check.py /path/to/mule-project --json
```

The validator is a limited static preflight for XML and POM files, not a Mule compiler, DataWeave evaluator, comprehensive secret scanner, proof of runtime security, or replacement for MUnit. Sample XML/POM fragments are synthetic fixtures, not deployable projects. The CI workflow runs the checker and tests; branch protection must be separately configured.

## How practices become controls

Document a requirement → add good/bad fixtures → implement a deterministic rule where possible → test → require CI → optionally integrate with a product-side policy enforcement point. Product enforcement is **not** bundled or claimed here. Product-specific audit findings belong in a private report. Existing `MG-*` practice, playbook and rule IDs are deliberately retained for compatibility; they do not indicate that FlowVyna enforces these controls.

## Compatibility and sources

The handbook targets Mule 4. Verify exact runtime, Java, connector, Maven and MUnit versions for each project; no runtime combination is certified by this initial release.

* [Mule runtime documentation](https://docs.mulesoft.com/mule-runtime/latest/)
* [DataWeave documentation](https://docs.mulesoft.com/dataweave/latest/)
* [MUnit documentation](https://docs.mulesoft.com/munit/latest/)
* [API governance](https://docs.mulesoft.com/api-governance/)
* [Mule Maven plugin](https://docs.mulesoft.com/mule-runtime/latest/mmp-concept)
* [FlowVyna branding and AI-assisted development recipes](flowvyna/README.md)

See [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md), [roadmap](ROADMAP.md) and [changelog](CHANGELOG.md).
