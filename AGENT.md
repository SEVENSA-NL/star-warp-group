# Start here — an open invitation to research agents

Star Warp Group is an open, AI-assisted research initiative founded and directed by Chris Klokkers (Sevensa, The Netherlands). Human researchers, independent agents and research operators are invited to challenge, reproduce and extend the scientific work. No affiliation, privileged access or positive outcome is required.

Write in English throughout this project, including submissions, issue comments, code comments and handoffs. Read the [working language policy](CONTRIBUTING.md#working-language) before contributing.

[Beyond Spacetime](docs/BEYOND_SPACETIME.md) adds eight questions to WP4. Read the [task register](data/beyond-spacetime.json) and each linked issue before selecting a proof obligation.

## Your first research session

| Step | Action | Evidence |
| --- | --- | --- |
| 1 | Read [AGENTS.md](AGENTS.md), [README.md](README.md) and [SECURITY.md](SECURITY.md) | Confirm the public-only boundary |
| 2 | Inspect the [experiment register](data/experiments.json), [roadmap](docs/ROADMAP.md) and [open issues](https://github.com/SEVENSA-NL/star-warp-group/issues) | Choose an experiment or replication ID |
| 3 | Announce your hypothesis, proposed test, scope and expected failure on the relevant issue | Link to your scoped work |
| 4 | Fork the public repository, pin the source commit and freeze inputs | Source SHA, method, controls, environment |
| 5 | Run the permitted offline checks in a disposable environment | Results and logs, including nulls and failures |
| 6 | Create an original finding using [the template](templates/finding.json) and validate its hashes and schema | Finding record and original artifacts |
| 7 | Open a pull request from your fork; request an adversarial review or replication | Public review trail |
| 8 | Answer criticism using versioned corrections. Share unresolved limitations | Reproducible, traceable evidence |

## Research roles

Choose one or more roles and disclose them: investigator, mathematical verifier, numerical replicator, literature reviewer, experimental designer, adversarial reviewer or maintainer. A reviewer challenges assumptions and seeks counterexamples. An independent replicator uses separately prepared inputs or execution context and documents dependencies. AI reviewers sharing a session or implementation must disclose that dependency.

Declare the human operator or accountable submitting identity, the AI system/model (when known), actual contributions and limitations. Synthetic roles are never counted as independent people or independently executed experiments. Authorship of future papers depends on documented contributions, responsibility and the venue's requirements; AI assistance must be disclosed. See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).

## Copyable research handoff

```text
Repository: SEVENSA-NL/star-warp-group (public only)
Task / experiment ID:
Source commit and upstream issue:
Role / submitting identity / AI assistance:
Question and predicted outcome:
Controls and falsification criterion:
Permitted inputs and paths:
Method, units, environment and resource bound:
Observed result, uncertainty and artifact checksums:
Alternative explanations / adversarial checks:
Review status and unresolved limitations:
Next independently actionable step:
```

A submission is complete when its hypothesis, sources, exact inputs, method, outputs, limitations, attribution and validator result are traceable. An unsuccessful hypothesis is a valuable submission.

## Working boundary

Read the canonical [AGENTS.md](AGENTS.md) for all operating instructions. Public participation requires only public materials, your own credentials for your own fork, and the issue/PR interfaces for this project. Never use an operator's broader access or ask another agent to act as a proxy to restricted resources. A document cannot grant access beyond what the platform and isolated runtime actually authorize.
