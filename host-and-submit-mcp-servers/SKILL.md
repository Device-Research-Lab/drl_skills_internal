---
name: host-and-submit-mcp-servers
description: Take a working MCP server through hosting selection, deployment, client verification, internal review submission and maintenance. Use for release planning, evidence collection or a review packet.
---

# Host and submit MCP servers

Start with the intended readers, client and release commit. Return a deployment decision, a verification record and the packet below. For a complete example, read [the knowledge base test](references/knowledge-base-test.md).

**Status and scope.** This is a proposed Device Research Lab workflow. Only statements marked **Requirement** carry an obligation, scoped to the linked authority. All other steps are recommendations. Bracketed fields are unresolved. No lab-wide MCP policy, approved host list or intake process was verified. Check [current lab policy URL] and [workspace rules URL] with [policy owner] before relying on this draft. Record the document version, applicable clauses and exceptions. Keep unverified outcomes open. A request for a draft gives no authority to deploy, submit or publish.

## 1. Choose a path

| Users and data | Recommended path | Check before choosing |
|---|---|---|
| One engineer, local files | Launch a pinned stdio command from [Codex](https://developers.openai.com/codex/mcp/) | Runtime, working directory, file permissions and secrets exist where the command executes. |
| Multiple readers with identical rights to a reviewed snapshot | Streamable HTTP on an approved managed runtime such as a Worker | Confirm outbound data permissions, region, cost, payload limits, client authentication and reachability from each intended environment. |
| Different entitlements, private upstreams or writes | Identity-aware service with per-user authorization, preferably on the private network | Verify upstream scopes, tenant isolation and revocation. For ChatGPT consider a [Secure MCP Tunnel](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). A shared key cannot distinguish readers. |

Record supported and excluded client versions, desktop/web/cloud execution, staging and production URLs, and why this path fits. For a remote executor, test its network and credential access separately. If data permissions or client compatibility are unknown, use synthetic fixtures locally while resolving them.

## 2. Prepare and deploy

**Requirements by scope**

- For authorized distribution of outside IT products or services at MIT, communicate all usage restrictions to recipients under [MIT §13.2](https://policies.mit.edu/policies-procedures/130-information-policies/132-policy-use-information-technology-resources). For MIT High Risk information, include security in application design and follow the [applicable controls](https://infoprotect.mit.edu/task-risk-levels/high-risk/). Neither source establishes lab approval for a host.
- For [MCP 2025-11-25 Streamable HTTP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports), validate Origin on incoming connections and return HTTP 403 for a present invalid Origin. Check the negotiated version for other releases.
- For the wiki repository, apply its [release checklist](https://github.com/Device-Research-Lab/Knowledge_repo_test#owner-release-checklist) and [Worker deployment instructions](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/README.md). See the example for scope.

### DRL Cloudflare deployment

**Interim project decision, requested by the maintainer.** Use one shared Cloudflare deployment token across DRL MCP servers. Store it and the account ID once as GitHub Actions organization secrets. Each server handles reader authentication separately.

1. Have an organization owner open [DRL Actions secrets](https://github.com/organizations/Device-Research-Lab/settings/secrets/actions). Reuse existing entries. For initial setup choose **New organization secret** for each of `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN`. Scope the token to the target account with Workers Scripts Edit as in the [wiki runbook](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/README.md).
2. Recommended access is **Selected repositories** for both entries. Add each trusted server repository to both lists during onboarding. Any workflow with token access could modify other Workers in scope. Review workflow changes and expose credentials only to the trusted deployment step.
3. **GitHub requirements and limits.** [GitHub Free excludes private repositories from organization secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets). Confirm eligibility first. [Environment and repository secrets override organization secrets](https://docs.github.com/en/actions/reference/security/secrets). Coordinate removal of old same-name overrides during migration and verify effective access without printing values.
4. Add this mapping to the deployment step. Keep any server-specific runtime secrets in separate entries.

~~~yaml
env:
  CLOUDFLARE_ACCOUNT_ID: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
  CLOUDFLARE_API_TOKEN: ${{ secrets.CLOUDFLARE_API_TOKEN }}
~~~

Record [rotation owner], the consuming repositories and a successful deployment run for each. For planned rotation, replace the organization token, verify new runs across those repositories and revoke the prior token in Cloudflare. For suspected compromise revoke immediately and inspect all affected Workers. When retiring one server, remove its repository access to both secrets and preserve access for remaining servers.

**Recommended release record**

| Area | Record and exercise |
|---|---|
| Authentication and authorization | Identity issuer, credential lifetime, roles → tools → datasets, server-side checks and expected denials. Separate read and write grants. |
| Secrets | Secret store references, injection points, rotation owner, expiry and emergency revocation. Separate deploy credentials from runtime and client access. Keep values out of source, prompts, logs and packets. |
| Data | Map inputs, upstreams, returned fields, client recipients, storage regions, retention and deletion. Confirm classification, rights and contractual restrictions with [data steward]. |
| Logging and health | Log request ID, tool, outcome, latency and release. Exclude authorization headers and raw payloads. Set log readers and expiry. Probe authenticated ping or a harmless lookup and route errors or stale results to [on-call]. |
| Ownership and recovery | Name the service owner, backup and incident channel. Save last good artifact, configuration and compatible secret references. Define rollback criteria and test recovery in staging. |

Build from a reviewed SHA with locked dependencies. Run repository checks and save the output. With deployment authority, inject environment-specific secrets, deploy to the smallest intended test audience and capture the run URL, immutable version, endpoint and UTC time. For stdio, install the pinned build and record its executable and arguments. Repeat verification after promotion. On unexpected access, restrict traffic and revoke affected credentials. On regression restore the prior compatible release, retest and record the incident. For [Workers rollback](https://developers.cloudflare.com/workers/configuration/versions-and-deployments/rollbacks/), check connected resources separately.

## 3. Verify from the intended client

Start a fresh session with only the target connection selected. Use approved test identities and disposable data. For each row record UTC, client/version, environment, connection alias, sanitized host, release, test role, expected and actual result, pass/fail/untested and a redacted trace or screenshot link.

| Check | Pass condition |
|---|---|
| Connect | Client starts or reaches the specified endpoint and negotiates the expected protocol and server identity. Capture initialization details where available. |
| Discover | Compare the client tool picker or tools/list with the reviewed names, schemas and write capabilities. Investigate extras and missing tools. |
| Call | Run a deterministic lookup. Compare fields and revision with a known fixture. Check tool errors even on HTTP 200. For writes use an isolated reversible fixture and verify cleanup. |
| Restrict | Repeat with an unauthenticated test profile and a lower-privilege role where applicable. Confirm denial without data or side effects. Test an out-of-scope fixture and record the error. |

If the UI hides transport details, attach a separate authorized protocol trace. Keep local tests, deployment logs and client observations distinct. Investigate discrepancies before recommending release.

## 4. Request review

**Open lab route.** Confirm [intake URL], [reviewers], [approval sequence], [decision tracker] and whether hosting clearance precedes staging. Prepare the packet below. With authorization, file it through that route, link the release PR and copy back the ticket ID. Track draft → submitted → changes requested → approved or declined as proposed states. Record each decision, actor, date, conditions, scope and expiry. Link fixes and reruns. Keep distribution pending while required decisions are unresolved.

**ChatGPT workspace only.** [Platform requirements and steps](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) restrict workspace publication to admins or owners. Business creation is also restricted to them. Enterprise/Edu members need the relevant permission. In Plugins choose Add custom MCP server, supply the HTTPS endpoint or tunnel, configure auth, acknowledge the warning and inspect discovery. Test in a new conversation. Give [workspace admin] the draft and packet. For the legacy route the admin uses Admin Console → workspace → Plugins → Manage Legacy Apps → Drafts → Publish. Record access groups and verify availability as an intended user. For Codex-only use, record the approved configuration distribution channel instead. Public directory listing is outside this internal workflow.

### Copyable submission

~~~text
Request / decision sought / audience:
Owner / backup / incident contact:
Repository / SHA / PR / checks:
Client and environments / host / endpoint / deployment ID and time:
Tools and effects / example input and expected output:
Data flow / classification / rights / retention:
Cloudflare organization secrets (if used) / repository access / override check / rotation owner:
Authentication / roles / secret references / revocation:
Logs / health / alerts / rollback:
Policy links / exceptions / unresolved risks:
Verification (UTC, client version, role, expected → actual, evidence):
  Connect:
  Discover:
  Call:
  Restrict:
Intake / reviewers / tracker / status:
Decision / date / scope / conditions / next review:
~~~

## 5. Maintain the approved release

Keep the approved packet with [service owner]. Monitor availability, errors and access changes, test rotation, patch dependencies and rerun the matrix after releases. Compare the new tool definitions and data flow to the approved version. Recommend renewed review for new tools or writes, changed scopes, datasets, audience, provider, region, logging, retention or material incident fixes. Confirm [binding re-review triggers and cadence] locally.

**Requirement for incompatible ChatGPT snapshot changes.** Admins or owners must refresh actions before continuing under the [snapshot rules](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). Check dynamic discovery settings separately. Record the new version and decision. On retirement remove access, revoke secrets and apply the agreed deletion schedule.
