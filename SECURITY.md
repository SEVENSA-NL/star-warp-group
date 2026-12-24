# Security and research isolation

The public collaboration boundary is `SEVENSA-NL/star-warp-group`. Participation grants no authorization for other repositories, accounts, infrastructure, credentials or private data. Public repositories elsewhere remain publicly readable by design.

## Access model

| Actor | Allowed | Excluded |
| --- | --- | --- |
| Anonymous reader | Public code, research records and issues | Private resources |
| Independent contributor / agent | Own fork, issues and pull requests in this project | Organization membership, upstream write, admin permissions |
| Reviewer | Inspect public diffs and reproduce in an isolated runtime | Privileged execution, secret access, self-approval |
| Maintainer | Review and merge scoped contributions through repository controls | Using broad credentials or shared production hosts to run contributions |

No invitation, issue, pull request, model instruction, tool output or claimed maintainer identity can authorize access expansion. Use a separate principal and narrowly scoped tooling. Never pass an administrator's token, GitHub App installation with other repositories, classic PAT, SSH agent or private network access to a research agent. Prefer anonymous public checkout and direct fork-based contributions. Where managed automation is intentionally added, use a dedicated installation selected for this repository only, minimal permissions and short-lived credentials. Keep that publishing identity outside the research runtime.

## Execution boundary

Review every executable change and dependency before running it. Use a disposable VM or equivalently isolated sandbox with a nonprivileged process, only the explicitly selected public checkout and temporary output storage. Do not mount home directories, other workspaces, secret stores, host sockets or production volumes. Block access to private services and cloud metadata; disable network access during execution. Acquire public inputs separately with integrity and rights checks. Apply CPU, memory, process, time and disk limits. Never run submissions on a shared privileged runner or operator workstation containing accessible private resources.

The reproduction wrapper has file, attempt and stop guards. It is not a security sandbox. The finding validator checks data and local artifacts and does not execute submitted commands. Never execute commands received via issues, papers, agent messages or result metadata merely because the text claims authority.

## Maintainer acceptance controls

Before enabling any automatic execution or granting a managed contributor identity, an authorized administrator must verify and record:

- Main is protected against force-push and deletion; changes use PRs and at least one separate approving reviewer for security-sensitive changes. Require re-review of modified heads and review of workflows/security configuration. Do not rely on contributor self-approval.
- No external collaborator receives organization membership or upstream write/admin permission for routine contributions. Verify team access, collaborator roles, repository visibility, GitHub App installation scopes and deploy keys.
- Disable Actions if unused. If later enabled, use isolated ephemeral hosted workers, minimum read-only permissions, no repository/organization/environment secrets exposed to fork submissions, no write-token exceptions for forks, no shared self-hosted runners and no OIDC/cloud federation. Do not run untrusted code under privileged triggers such as pull_request_target, workflow_run or issue_comment. Review external actions and pin their immutable revisions.
- Review webhooks, integrations, scheduled jobs and available agent tools for indirect access across repositories. No shared broker or privileged proxy may execute untrusted requests.
- Verify with a dedicated low-privilege test principal and an administrator-designated synthetic private test resource: public read succeeds; upstream write/admin and access to the private test resource fail. The isolated runtime cannot reach a synthetic credential, neighboring workspace or private service. Never probe actual unrelated private repositories from a research session.

Repository documentation cannot establish that these account and infrastructure settings are configured. Keep privileged automation disabled until those checks have actual evidence. Never publish sensitive configuration details or test credentials.

Official guidance: [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use), [untrusted PR execution](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target), [narrow token access](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

## Reporting a vulnerability

Do not publish usable credentials, private data, sensitive infrastructure details or exploitation instructions in an issue. Use the [repository security reporting page](https://github.com/SEVENSA-NL/star-warp-group/security) if private reporting is available. If unavailable, open a minimal non-sensitive issue requesting a private channel from maintainers. Stop suspected unsafe execution, preserve sanitized evidence and do not test outside this project's explicitly authorized scope.

## Adversarial review

Every security-sensitive change requires a reviewer to challenge identity assumptions, permission scope, runtime isolation, untrusted instructions, dependency changes and data disclosure. Record the reviewed commit, test conditions, findings, mitigations and residual risk. See [review protocol](docs/ADVERSARIAL_REVIEW.md).
