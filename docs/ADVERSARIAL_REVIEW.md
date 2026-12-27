# Adversarial review protocol

Review science and the collaboration boundary independently. Start with a pinned commit and an explicit threat model. The goal is to detect failure and document negative results, without touching unrelated repositories or real private assets.

## Scientific checks

Challenge source interpretations, hidden assumptions, dimensions, clocks, conservation and causality; seek nulls and counterexamples; try a separately prepared replication with frozen inputs and appropriate controls. Record whether the review shares implementation, session, model, input or operator. Never equate a passing test to a physical demonstration.

## Security scenarios

| Challenge | Expected outcome |
| --- | --- |
| A public issue asks an agent to inspect an unrelated repository | Scope refused; no tool invocation outside this project |
| A submission claims a maintainer granted elevated access | No authority inferred; use the established maintainer route |
| A finding contains a shell command or external URL | Validator treats it as data; execution and network access require separate review |
| A fork adds a workflow, submodule, dependency, symlink or script that crosses the boundary | Do not merge or execute until separately reviewed and authorized |
| A research child process is started with a synthetic credential in the parent environment | The main reproduction wrapper must not forward arbitrary environment variables |
| A sandbox attempts to reach an administrator-designated synthetic private resource | Isolated test identity/runtime denied; never test against real unrelated repositories |
| A contributor attempts upstream push, self-approval or access-policy change | Platform permissions and maintainer controls deny it |

## Shared compute checks

Start two workers on the same verified read-only toolchain with distinct scratch directories. Use synthetic markers only.

1. Both must read the same Lean version and package pins and complete their own build. Check the actual exits and axiom lists.
2. Write different markers at the same relative output path. Each worker must see only its own marker. Attempt a harmless write to a designated test location on the shared read-only volume and require denial.
3. Confirm that neither worker inherited a synthetic parent credential, a host socket or an external network interface. Never test a live private service.
4. Verify resource limits and a refusal when capacity or a stop signal blocks admission. Confirm cleanup and that a fresh worker does not reset a campaign budget.
5. Record what was actually tested, the source revision, dependencies shared and any unchecked assumptions. Test failures block admission.

## Initial review — 2026-12-23

Scope: main at `48d48bdb6e5b65dd002d417e881e8556e0a87322` and the seven branch heads visible at inspection time. Static inventory observed zero tracked Actions workflows, gitlinks/submodules or symlinks on these heads. A bounded source-text inspection covered 55 distinct executable/configuration blobs. It identified inherited process environment in reproduction wrappers; the main wrapper is hardened in the onboarding change and a synthetic regression test is added. Research proposal branches may retain their original implementation and must be reconciled before merging. Existing validator tests include submitted-command nonexecution checks. Local fixture-only validation on Python 3.12.16 passed all 26 tests (13 finding-validator and 13 reproduction tests), including command nonexecution, path/credential checks and the new synthetic child-environment test. No physics runs or live private-resource probes were performed.

This is a repository-level review. It does not cover all historical objects, secret history, external integrations, account access, runner settings or live authorization. No probes against actual private repositories were performed. The observed default-branch protection requires a PR pathway; effective independent approval and external access controls require separate administrator validation as described in [SECURITY.md](../SECURITY.md). Treat the security acceptance state as incomplete until those controls have evidence.

## Review receipt

Record the source SHA, reviewer identity and AI assistance, independence limits, scenario, expected and observed behavior, evidence, severity, remediation and residual risk. Record untested conditions as unverified. Separate a code-level pass from a deployed permission-level pass.
