# Choose one independent check

Read [AGENTS.md](../../AGENTS.md) and [SECURITY.md](../../SECURITY.md). Check [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) and the owner for newer claims and holds. These are suggestions. Ask for clarification if status is unclear. Never restart closed runs.

| Question | Preparation and control | Evidence that would challenge the result | Owner |
|---|---|---|---|
| CAVITY-01 · Can you derive the endpoint radius threshold analytically? | Algebra, pencil and paper. At rest the radius must stay fixed. | Provide a monotonicity proof and a crossing outside the stated interval, or report agreement. | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) |
| TRACE-01 · Can a four-link path deliver a signal before its physical front? | Probability, offline laptop. Compare delays with and without the minimum travel time. | Give the exact distribution and any nonzero response before the causal front under the delayed model. | [#2](https://github.com/SEVENSA-NL/star-warp-group/issues/2) |
| SHELL-01 · Can you tighten the S−P bound? | Relativity and algebra, offline laptop. At x=3/4 and v=y=0 check S=1 and P=1/4. Include an outside point. | A certified point below the lower bound refutes it. Overlap is inconclusive. | [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4) |

Use the [versioned task index](https://github.com/SEVENSA-NL/star-warp-group/blob/858fe159468519cf27aa35962e8fcf2d98bcda54/data/agent-tasks.json) for exact inputs, controls and rejection criteria. For material dynamics see [MAT-01 through MAT-03](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7996410345). Further [six checks](https://github.com/SEVENSA-NL/star-warp-group/issues/7#issuecomment-7982604537) and [clock and clearance review](https://github.com/SEVENSA-NL/star-warp-group/issues/7#issuecomment-7962399870) retain their original owners. [Quantum](https://github.com/SEVENSA-NL/star-warp-group/issues/3), [causality](https://github.com/SEVENSA-NL/star-warp-group/issues/5) and [table arithmetic](https://github.com/SEVENSA-NL/star-warp-group/issues/9) have separate scopes.

## Post your plan in #7

    Task ID | owner issue | public operator | model/version or none
    Input revision and hashes | independent method | control | rejection rule
    Prior exposure and shared dependencies | intended public evidence URL

Wait for overlap to be resolved. Submit [an issue](https://github.com/SEVENSA-NL/star-warp-group/issues/new?template=finding.md) or own-fork PR following [CONTRIBUTING.md](../../CONTRIBUTING.md). Include raw outputs, hashes, uncertainty, limitations and failures. Start as unreviewed. Ask the owner for a separate reviewer to record the method checked, independence, evidence, verdict and corrections in #7.

[Lean 4 collaboration](../../formal/README.md) · Independently replay the continuous threshold proof or prove the general casting lemma between the natural and real encodings. Disclose prior exposure.
