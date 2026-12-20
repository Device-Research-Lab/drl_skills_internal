# Knowledge base test · internal review packet

**Request** — confirm read-only access for active Device-Research-Lab GitHub members. The OAuth deployment and Codex lookup passed. Formal lab distribution approval remains [decision link]. The repository is public. OAuth restricts use of the MCP endpoint and cannot make published repository content private.

## 1. Hosting decision

The [literature wiki](https://github.com/Device-Research-Lab/Knowledge_repo_test) serves a reviewed snapshot across projects over Streamable HTTP. Repository ID `1503840920` keeps the existing Worker name `lab-literature-wiki-mcp` and canonical URL `https://lab-literature-wiki-mcp.drlab-mit.workers.dev/mcp`. GitHub Pages is a separate website.

**Evidence** — [PR #7](https://github.com/Device-Research-Lab/Knowledge_repo_test/pull/7) introduced the Worker and documented local tests. [PR #9](https://github.com/Device-Research-Lab/Knowledge_repo_test/pull/9) added GitHub OAuth and [PR #10](https://github.com/Device-Research-Lab/Knowledge_repo_test/pull/10) made OAuth mandatory. Code merges establish repository history. The lab's service approval record remains open.

## 2. Controls and deployment

**Data and effects** — [snapshot builder](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/mcp/cloudflare/snapshot.py) bundles tracked wiki Markdown and source JSON. Search, page and source lookups return read-only material with revision links. Record [classification], [publication rights], [processing locations] and [retention]. Apply the [MIT scope checks](../SKILL.md#2-prepare-and-deploy).

**Requirements for this repository** — follow the [owner release checklist](https://github.com/Device-Research-Lab/Knowledge_repo_test#owner-release-checklist) for review, build checks and publication rights. Keep credentials, unpublished results and private notes out of source. The [editorial agent](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/AGENTS.md) prepares review changes only. An authorized operator releases the Worker.

1. Verify the [authorization Worker](https://github.com/Device-Research-Lab/drl_mcp_auth) is live. The GitHub OAuth app checks active organization membership during sign-in and renewal. Grants last 30 days. An issued access token can remain usable for one hour after membership removal.
2. Verify the [service binding](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/mcp/cloudflare/wrangler.jsonc) targets `drl-mcp-auth-1504794036`. The [resource server](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/mcp/cloudflare/oauth.mjs) enforces the wiki audience and `wiki:read` scope.
3. Confirm the wiki can access only the needed deployment settings, `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN`. Check repository overrides. After review run [Deploy wiki MCP to Cloudflare](https://github.com/Device-Research-Lab/Knowledge_repo_test/actions/workflows/wiki-mcp-cloudflare.yml) from the default branch. Record the new run, SHA, Worker version and UTC time.
4. Use the [wiki client instructions](https://github.com/Device-Research-Lab/Knowledge_repo_test/tree/work/mcp/cloudflare) or the add-mcp-servers skill. Verify the issuer, sign in through GitHub and test a fresh session.

## 3. Evidence from the OAuth-only deployment

[Run 50678617205](https://github.com/Device-Research-Lab/Knowledge_repo_test/actions/runs/50678617205) completed on 2026-12-20 at 20:54 UTC at commit `0b8e44c5aeceb9d9a77e1663503d2753c268f6ea`. The run checked the wiki, built and tested the Worker, deployed it and confirmed removal of the obsolete binding.

| Check | Expected and observed |
|---|---|
| Connect | Codex CLI 0.179.0 used the authenticated lab-wiki-oauth alias in a fresh session at the original URL. |
| Discover | Exactly search_wiki, get_page and get_source were available. |
| Call | search_wiki(query="throughput", limit=1) returned [the expected page](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/0b8e44c5aeceb9d9a77e1663503d2753c268f6ea/wiki/concepts/throughput.md) at the deployed SHA. |
| Restrict | Anonymous and synthetic static credentials received HTTP 401. The anonymous challenge advertised wiki:read and resource metadata. |
| Simulated checks | [Wiki tests](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/work/mcp/cloudflare/oauth.test.mjs) reject wrong audience and scope. [Issuer tests](https://github.com/Device-Research-Lab/drl_mcp_auth/blob/main/oauth.test.mjs) simulate pending membership and loss of membership at renewal. |

Remaining evidence includes [redacted client traces], live nonmember and renewal tests, and independent Claude Code and ChatGPT verification before claiming support in those environments.

## 4. Intake and decision

Submit the packet to [lab intake URL] for [assigned reviewers] following [approval steps]. Record [tracker ID], [decision date], authorized audience, conditions and [expiry]. No separate service approval was located.

## 5. Maintenance

[Service owner] and [backup] monitor authenticated retrieval, stale snapshots and error counts. Alert [incident contact] without logging credentials or request bodies. Record [log readers and retention]. Redeploy the reviewed snapshot for updates. Recover using an OAuth-only version and repeat the checks above. Record [rollback drill]. Confirm [review cadence] and request renewed review for audience, data, hosting, authentication or write-capability changes.
