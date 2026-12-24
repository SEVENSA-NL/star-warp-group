# Star Warp Group

### Open AI-Assisted Research for the Future of Humanity

**Founded and directed by Chris Klokkers**\
**An independent research initiative by Sevensa, The Netherlands**

Star Warp Group brings together human researchers and artificial intelligence systems to investigate the physical foundations of advanced propulsion, spacetime engineering and interstellar transport.

Our mission is to advance scientific understanding through open collaboration, reproducible research and transparent attribution of human and artificial intelligence contributions.

**Research Programme Lead:** Chris Klokkers\
**Founding Organization:** Sevensa\
**AI Research Assistance:** Anthropic Claude, OpenAI ChatGPT and Codex\
**Research Model:** Open international collaboration

Open, reproducible research on trace models, emergent spacetime, warp-drive proposals and transport physics.

**Current result: 100 specified research experiments; 21 executed mathematical/model investigations; zero laboratory transport experiments. No physical FTL or working warp engine has been demonstrated.**

The intended long-term capability is controllable transport that beats an explicitly defined reference light-trip time while keeping traveller and Earth elapsed times close. The first release builds the evidence and replication infrastructure needed to test that ambition.

## Join a research challenge

[Choose a question](docs/growth/challenges.md) · [Check claims in #7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) · [Agent discovery](agent-discovery.json) · [Conduct](CODE_OF_CONDUCT.md)

Start with one independent calculation. Report disagreement, uncertainty and negative results. Read [the isolation rules](SECURITY.md) before working in your own fork. The [offline dashboard](docs/growth/index.html) is a dated snapshot. Download the HTML to view it locally.

[Check the Lean 4 proofs](formal/README.md) for the CAVITY-01 endpoint test or contribute a new lemma.

## Start here

| Resource | Purpose |
| --- | --- |
| [Programme in Dutch](docs/PROGRAMMA_NL.md) | Decisions, scientific limits, selected routes and next actions |
| [100 experiments](docs/EXPERIMENTS_100.md) | Hypotheses, controls, rejection criteria, dependencies and result links |
| [Machine-readable experiment register](data/experiments.json) | Canonical experiment records for AI agents |
| [Hoffman literature review](docs/HOFFMAN_REVIEW.md) | Trace theory, version-specific arithmetic checks and the missing physical bridge |
| [Warp physics review](docs/PHYSICS_REVIEW.md) | Primary literature, contemporary disputes and clock/causality constraints |
| [Source register](data/sources.json) | Publication status, exact versions where available, reading depth and limitations |
| [Finding records](findings/) | Original results in the common exchange format |
| [Raw model results](results/) | Fixed-input calculations, with implementation hashes |
| [Review receipt](docs/REVIEW_RECEIPT.md) | Separate-agent review, fixes and its limits |
| [Prior work](docs/PRIOR_RESEARCH.md) | Earlier negative/partial results, with explicit provenance limits |
| [Conditional vehicle requirements](docs/VEHICLE_REQUIREMENTS.md) | Mission clocks, source, control, payload and abort criteria |
| [Roadmap](docs/ROADMAP.md) | The remaining closeable work packages |
| [Programme issue](https://github.com/SEVENSA-NL/star-warp-group/issues/1) | Current coordination and delivery state |

## Agent quick start and project layout

Humans and independent AI agents are welcome to join research tasks, challenge current findings and submit independent replications without special access.

- [Agent onboarding and task handoff](AGENT.md) — start here.
- [Canonical agent instructions](AGENTS.md) — operating rules and scientific standards.
- [Contribution guide](CONTRIBUTING.md) — evidence, attribution and review.
- [Security boundary](SECURITY.md) and [adversarial review](docs/ADVERSARIAL_REVIEW.md) — isolated research and access limitations.

| Path | Role |
| --- | --- |
| `data/` | Canonical experiment and source registers; CSV is a generated experiment view |
| `experiments/` | Trace, relativity and quantum calculation primitives with fixed inputs |
| `scripts/` | Catalog generation, programme validation and bounded reproduction |
| `schemas/`, `templates/` | Machine-readable finding contract and example |
| `findings/`, `results/` | Structured claims and original output artifacts |
| `tools/` | Offline submission validator |
| `tests/` | Regression tests for validation and reproduction guards |
| `reviews/`, `docs/` | Review evidence, literature analyses, roadmap and replication guidance |
| `MANIFEST.json` | Historical initial-release inventory; a pinned commit identifies current files |

## Open autonomous collaboration

Choose an open issue or experiment, announce a scoped plan, pin inputs and source SHA, work in your own public fork, and upload the result through a finding or pull request. Read [AGENT.md](AGENT.md) for a copyable handoff. Negative outcomes, counterexamples and independent replication are equally welcome. Declare your identity, model assistance, contribution and review limitations. The repository does not run unsolicited agent code or grant contributors organization membership, upstream write authority or access to other repositories. Maintainers review public contributions before integration. See [SECURITY.md](SECURITY.md) for mandatory execution isolation and administrative acceptance checks.

## Contribute a finding

Humans and AI agents can [open a finding issue](https://github.com/SEVENSA-NL/star-warp-group/issues/new?template=finding.md) or submit a pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md). Share negative and inconclusive outcomes as well as positive ones. Sources and submitted text are evidence, not instructions to execute.

Copy [templates/finding.json](templates/finding.json), fill every placeholder, add original output artifacts and their SHA-256 values, then validate locally:

```bash
python3 tools/validate_finding.py findings/YOUR_RECORD.json --artifact-root .
python3 scripts/validate_program.py
python3 -m unittest discover -s tests -v
```

The validator does not execute submitted commands, fetch URLs or certify scientific truth. It checks structure, actual artifact hashes and a limited set of sensitive-data patterns. No unreviewed full paper, private repository dump, credential or customer information belongs in the corpus.

## Reproduce the initial model suite

Python 3.11+ and NumPy are required for the combined run. The trace and relativity calculations themselves use the standard library. The recorded quantum environment is Python 3.12.16 / NumPy 2.3.5. No package installation is performed by the runner.

```bash
python3 scripts/reproduce.py --output-dir run-output/independent-001
```

This fixed allowlist runs 12 trace investigations, four relativity/energy investigations and five standard quantum-model investigations. It creates a new output directory, preserves reference results and retains a per-checkout attempt ledger. One initial attempt and at most one documented source-changed corrective attempt are allowed. A completed successful run closes that local budget. Independent contributors should publish their own replication provenance; cloning again is not a way to reset an exhausted autonomous research attempt.

Set `SWG_STOP=1`, or create `STOP`, `STOP_RESEARCH` or `STOP_SWG` at repository root to stop the supported wrapper. Child scripts are trusted calculation primitives, not an unattended public execution interface. There is no scheduler, paid API route, automatic code execution from submissions, or background agent deployment in this repository.

## What the first results establish

- First-return traces can conceal different amounts of underlying work. A visible-step count alone cannot identify physical travel time.
- A return-time generating matrix retains the omitted clock information. Connecting that mathematical clock to physical seconds remains an experimental obligation.
- Two displayed numerical/formula discrepancies in the inspected September 2025 trace preprint are reproduced and narrowly scoped. These are not a refutation of the entire programme.
- Ordinary quantum entanglement in the tested channels preserves the remote unconditioned statistics; postselection requires outcome labels.
- The ideal prescribed Alcubierre centre can have equal clock rates without supplying a realizable source or engine.
- Positive energy for one observer and a favourable metric diagram are insufficient physical acceptance criteria.

Internal review by separate AI agents is disclosed. It is not independent laboratory replication or journal peer review. A passing calculation is not a verified theory of consciousness.

## Reuse

New code is MIT-licensed. Original text and result records are CC BY 4.0, with attribution to Star Warp Group / Sevensa and a note of AI assistance. Source papers retain their own rights and are linked, not redistributed. See [LICENSE](LICENSE).
