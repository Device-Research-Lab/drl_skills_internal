---
name: host-and-submit-mcp-servers
description: Take a working MCP server through hosting selection, deployment, client verification, internal review submission, GitHub discovery and maintenance. Use for release planning, evidence collection or a review packet.
---

# Host and submit MCP servers

Start with the intended readers, client and release commit. Return a deployment decision, a verification record and the packet below. For a complete example, read [the knowledge base test](references/knowledge-base-test.md).

**Status and scope.** This is a proposed Device Research Lab workflow. Only statements marked **Requirement** carry an obligation, scoped to the linked authority. All other steps are recommendations. Bracketed fields are unresolved. No lab-wide MCP policy, approved host list or intake process was verified. Check [current lab policy URL] and [workspace rules URL] with [policy owner] before relying on this draft. Record the document version, applicable clauses and exceptions. Keep unverified outcomes open. A request for a draft gives no authority to deploy, submit or publish.

## 1. Choose a path

| Users and data | Recommended path | Check before choosing |
|---|---|---|
| One engineer, local files | Launch a pinned stdio command from [Codex](https://developers.openai.com/codex/mcp/) | Runtime, working directory, file permissions and secrets exist where the command executes. |
| Multiple readers with identical rights to a reviewed snapshot | Streamable HTTP on an approved managed runtime such as a Worker | Confirm outbound data permissions, region, cost, payload limits, client authentication and reachability from each intended environment. |
| Different entitlements, private upstreams or writes | Identity-aware service with per-user authorization, preferably on the private network | Verify upstream scopes, tenant isolation and revocation. For ChatGPT consider a [Secure MCP Tunnel](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). Document which identities may access each tool. |

Record supported and excluded client versions, desktop/web/cloud execution, staging and production URLs, and why this path fits. For a remote executor, test its network and credential access separately. If data permissions or client compatibility are unknown, use synthetic fixtures locally while resolving them.

## 2. Prepare and deploy

**Requirements by scope**

- For authorized distribution of outside IT products or services at MIT, communicate all usage restrictions to recipients under [MIT §13.2](https://policies.mit.edu/policies-procedures/130-information-policies/132-policy-use-information-technology-resources). For MIT High Risk information, include security in application design and follow the [applicable controls](https://infoprotect.mit.edu/task-risk-levels/high-risk/). Neither source establishes lab approval for a host.
- For [MCP 2025-11-25 Streamable HTTP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports), validate Origin on incoming connections and return HTTP 403 for a present invalid Origin. Check the negotiated version for other releases.
- For the wiki repository, apply its [release checklist](https://github.com/Device-Research-Lab/Knowledge_repo_test#owner-release-checklist) and [Worker deployment instructions](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/mcp/cloudflare/README.md). See the example for scope.

### DRL Cloudflare deployment

**DRL project defaults.** Use one production Worker per server repository. Use [DRL GitHub OAuth](https://github.com/Device-Research-Lab/drl_mcp_auth) for reader access. The issuer currently authorizes only the wiki. Register each additional service explicitly before rollout.

#### Derive the endpoint before deployment

Use the server repository's [GitHub Actions variables](https://docs.github.com/en/actions/reference/variables-reference), never the skills repository or a copied Worker name. Run this Python step before any Worker or secret write. Preserve the full numeric ID when shortening the slug to fit the [workers.dev naming rules](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/).

~~~python
import os
import re

owner, repo = os.environ["GITHUB_REPOSITORY"].split("/")
rid = os.environ["GITHUB_REPOSITORY_ID"]
if owner.lower() != "device-research-lab" or not re.fullmatch(r"[1-9][0-9]*", rid):
    raise SystemExit("Check the DRL repository and numeric ID")
if rid == "1503840920":
    name = "lab-literature-wiki-mcp"
else:
    budget = 63 - len("drl--") - len(rid)
    slug = re.sub("[^a-z0-9]+", "-", repo.lower()).strip("-")
    slug = slug[:budget].rstrip("-")
    if budget < 1 or not slug:
        raise SystemExit("Resolve invalid repository slug or ID before deployment")
    name = f"drl-{slug}-{rid}"
with open(os.environ["GITHUB_ENV"], "a") as output:
    print(f"WORKER_NAME={name}", file=output)
~~~

For example, `Lab_Data` with illustrative ID `12345` yields `https://drl-lab-data-12345.<account-subdomain>.workers.dev/mcp`. The [original wiki Worker](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/mcp/cloudflare/wrangler.jsonc) alone keeps its existing account, hostname and path. Forks have different IDs.

In the next step pass `--name "$WORKER_NAME"` to Wrangler deploy and target that same Worker for secret writes. Check the configured account, effective name and routes against the intended endpoint. Stop on a copied target, unexplained existing Worker or change from the recorded URL, including after a repository rename. Resolve ownership or plan migration before proceeding. Verify the hostname from Wrangler output before sign-in. For multiple Workers per repo, agree distinct names before deployment.

#### Connect a new server to GitHub OAuth

1. Record the canonical HTTPS MCP URL, allowed members, tools and scopes. In the [authorization service](https://github.com/Device-Research-Lab/drl_mcp_auth/blob/main/worker.mjs), add the resource to the allowlist and update consent, issuance and validation for that specific audience. Keep the wiki read scope isolated. Enforce any narrower team or write permissions separately. Test that a token for one server fails on another.
2. Deploy the reviewed issuer change first. Keep GitHub client credentials and the OAuth KV binding confined to the auth service. The issuer checks active Device-Research-Lab membership at sign-in and renewal. Access tokens last one hour and grants last 30 days. For urgent removal, revoke affected grants and account for outstanding access tokens.
3. Follow [Cloudflare’s resource server guide](https://developers.cloudflare.com/agents/model-context-protocol/protocol/authorization/) and the [wiki implementation](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/mcp/cloudflare/oauth.mjs). Bind `AUTH_SERVER` to `drl-mcp-auth-1504794036` in the same account. Publish protected resource metadata pointing to `https://drl-mcp-auth-1504794036.drlab-mit.workers.dev`. Validate the audience over the service binding and enforce required scopes before serving tools. Fail closed on validation errors.
4. Give trusted deployment repositories access to the two [organization Actions secrets](https://github.com/organizations/Device-Research-Lab/settings/secrets/actions) below. Scope the Cloudflare token to the lab account with Workers Scripts Edit. Expose these values only to the deployment step. [GitHub Free excludes private repositories from organization secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets). Check [secret precedence](https://docs.github.com/en/actions/reference/security/secrets) and confirm availability without printing values.

~~~yaml
env:
  CLOUDFLARE_ACCOUNT_ID: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
  CLOUDFLARE_API_TOKEN: ${{ secrets.CLOUDFLARE_API_TOKEN }}
~~~

5. Verify anonymous requests return 401 with resource metadata. Check the discovery issuer and complete GitHub sign-in in a fresh client using the add-mcp-servers skill. Test invalid audience, insufficient scope, nonmembership and renewal after removal with controlled fixtures. Record which results came from simulation. Roll back only to versions that enforce OAuth.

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
Repository ID / derived Worker name / confirmed hostname or exception:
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

## 5. Publish an approved DRL reader for discovery

For an authorized release of a DRL OAuth reader, publish discovery metadata as part of rollout after client verification. Skip infrastructure such as authorization services. For planning or review only, prepare a draft and leave the topic unchanged.

1. In the server repository create root `mcp.json` on its default branch. Use the verified production URL, issuer, least-privilege resource scopes and actual tool names. Retain the existing client alias. Use a harmless documented lookup with public test data. This is a DRL discovery record, not an executable client configuration. Never include tokens, headers, secrets or launch commands.
2. Validate with `python3 ../add-mcp-servers/scripts/discover.py --check /absolute/path/to/mcp.json` from this skill directory. Compare the record with live protected-resource metadata and tool discovery, then publish through the repository's usual review process.
3. Once the manifest is readable on the default branch, run `gh repo edit Device-Research-Lab/<repository> --add-topic mcp-server` with the actual repository name. Preserve existing topics. If permission is denied, record the remaining maintainer action.
4. Run `python3 ../add-mcp-servers/scripts/discover.py` and verify that the new entry appears exactly once, with the intended alias and endpoint. Check `gh search repos --owner Device-Research-Lab --topic mcp-server --json fullName` after indexing. Record the manifest commit, discovery result and read test in the release record.

### Manifest format

Replace every placeholder with observed production values. List every exposed tool. The verification arguments must match the chosen tool's schema.

~~~json
{
  "version": 1,
  "name": "<display name>",
  "alias": "<client-alias>",
  "description": "<short purpose>",
  "transport": "streamable-http",
  "url": "<verified HTTPS MCP URL>",
  "auth": {
    "type": "oauth",
    "issuer": "<verified issuer URL>",
    "scopes": ["<resource scope>"]
  },
  "tools": ["<read tool>"],
  "verification": {"tool": "<read tool>", "arguments": {}}
}
~~~

## 6. Maintain the approved release

Keep the manifest synchronized with changes to endpoints, scopes, tools and verification calls. Recheck discovery after changes. On authorized retirement remove only the `mcp-server` topic before withdrawing the manifest and disabling the service.

Keep the approved packet with [service owner]. Monitor availability, errors and access changes, test rotation, patch dependencies and rerun the matrix after releases. Compare the new tool definitions and data flow to the approved version. Recommend renewed review for new tools or writes, changed scopes, datasets, audience, provider, region, logging, retention or material incident fixes. Confirm [binding re-review triggers and cadence] locally.

**Requirement for incompatible ChatGPT snapshot changes.** Admins or owners must refresh actions before continuing under the [snapshot rules](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). Check dynamic discovery settings separately. Record the new version and decision. On retirement remove access, revoke secrets and apply the agreed deletion schedule.
