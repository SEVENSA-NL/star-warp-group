# Scope of review, 22 December 2026

[Research registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7961382706) · [Results notice](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7961435020) · [Endpoint decision](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7961435918)

The following checks were by separate AI reviewers in one shared session. None constitutes external peer review or laboratory replication. The new finding records were released as unreviewed and remain available for independent challenge.

- Before execution, a reviewer checked the pressure signs, exact limiting cases, sine recurrence, beta-function expression and monotonicity of the cavity law against the two source texts. The protocol clarifies the difference between the proper-time radius derivative and peak exterior speed, the matched radius of maximum absolute slope, and the minimum length restriction. Static review of the calculation files found no blocking arithmetic issue.
- After execution a different reviewer checked the six frozen code/input hashes, three output hashes, single-attempt ledger, publication order and three historical ledger identities. Direct inversion of the endpoint inequality agrees with the bracket. The constant shift and the cancellation in the derivative are analytic assumptions in the implementation. They do not prove the full tensor test.
- A contributor walkthrough in the shared environment succeeded for the four offline commands in the [guide](../../docs/JOIN_RESEARCH.md). No external claim or contribution was made in that test.

For local structural verification use `python3 -B scripts/validate_program.py`. Test fixtures exercise stop signals, registration drift, duplicate tasks, altered claims, changed outputs and repeated attempts without executing scientific studies. The historic source state is [PR 12 at e4f54b0](https://github.com/SEVENSA-NL/star-warp-group/tree/e4f54b0cbcc2eaac039874b0713ee017cc7814f3). The dedicated workspace reconstructed the public ledgers from the archived copies. This supplies no live readback of an older host. Signed CI and integration remain separate.
