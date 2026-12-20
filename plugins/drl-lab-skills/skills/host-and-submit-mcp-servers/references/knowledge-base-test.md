# Knowledge base test · draft internal submission

**Decision sought** — authorize read-only Codex access for [approved lab readers] to the literature wiki. Status on 2026-12-20 is **draft, partially verified**. No submission was sent. The [implementation PR](https://github.com/Device-Research-Lab/Knowledge_repo_test/pull/7) merged. Its review and comment lists returned no entries. No separate service approval or reviewer assignment was located.

## 1. Hosting decision and release record

**Owner / backup / incident contact** — [service owner], [backup], [incident channel]. Confirm who administers Cloudflare and who grants reader access.

**Repository / SHA / checks** — [Device-Research-Lab/Knowledge_repo_test at 5019c9f](https://github.com/Device-Research-Lab/Knowledge_repo_test/tree/5019c9fde2edea896f5fb383772841d94894c96c). PR #7 reports validation of 127 pages and 112 source records, four passing wiki tests and two passing Worker tests. Local workerd rejected a missing token with 401 and served the index with a valid token. [Literature wiki CI](https://github.com/Device-Research-Lab/Knowledge_repo_test/actions/runs/50568616036) succeeded on the PR head. The PR explicitly reports no live deployment during its validation.

**Client / host / deployment** — Codex across projects, Cloudflare Workers Free, Streamable HTTP. A single snapshot fits readers with identical permissions. A shared token makes individual revocation impossible. Revisit the design for different access levels. GitHub Pages serves a separate website. Confirm [account], [environment], [deployment run URL], [Worker version], [UTC] and the actual hostname from Wrangler output before registering a new connection.

## 2. Controls and deployment walkthrough

**Repository requirements.** The [owner checklist](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/README.md) calls for review, a build check, blocked direct pushes and bypasses, and review of publication rights and workflow changes. Keep private notes, unpublished results and credentials outside the repository. The [editorial agent instructions](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/AGENTS.md) prohibit the editorial agent from publishing, merging or changing settings. Hand deployment to an authorized operator.

**Tools and data** — [Worker](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/worker.mjs) exposes search_wiki, get_page and get_source. The [build](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/snapshot.py) bundles tracked wiki Markdown and source JSON. Queries go to the Worker and matching content with revision links goes to Codex. Confirm [classification], [redistribution rights including source records], [approved processing locations] and [retention]. Apply the [MIT scope checks](../SKILL.md#2-prepare-and-deploy).

**Preserved endpoint.** Repository ID `1503840920` keeps [Worker name lab-literature-wiki-mcp](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/wrangler.jsonc). Keep the existing Cloudflare account, workers.dev subdomain and `/mcp` path. Confirm the deployed URL against the current client before changing authentication.

**Proposed migration, unverified.** Follow the [organization secret steps](../SKILL.md#drl-cloudflare-deployment). Confirm all shared-token readers may access this wiki. Grant the wiki repository access to `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN` and `DRL_MCP_TOKEN`. Confirm [plan eligibility], [absence of overrides], [rotation owner] and [deployment run]. The [existing workflow](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/.github/workflows/wiki-mcp-cloudflare.yml) reads a wiki-specific secret. In a reviewed workflow change replace just its reader mapping under the deploy step’s `env` with the following line.

~~~yaml
LAB_WIKI_MCP_TOKEN: ${{ secrets.DRL_MCP_TOKEN }}
~~~

The [deployment script](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/deploy.mjs) requires 64 lowercase hexadecimal characters and writes the legacy Worker binding. Keep that binding name. Coordinate client cutover with redeployment and retain current settings until ready.

**Requirements for this GitHub deployment path** from the [runbook](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/README.md) and [workflow](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/.github/workflows/wiki-mcp-cloudflare.yml)

1. Verify the existing workers.dev target and the reviewed secret mapping. Distribute the shared reader credential through the approved secret manager only to authorized readers.
2. For a new release after review, run **Actions → Deploy wiki MCP to Cloudflare → Run workflow** on the default branch. Confirm the selected SHA. Save the wiki check, npm ci, build, test and deploy results plus the Worker version and hostname. For an existing release first retrieve these records from the operator.
3. After cutover, inject `DRL_MCP_TOKEN` into Codex. Update existing connections in place or use the command below for a new client with the current subdomain. In a fresh session verify reader access and rejection of the previous credential before retiring the legacy GitHub secret. Record redacted results.

~~~sh
codex mcp add lab-wiki-cloudflare \
  --url 'https://lab-literature-wiki-mcp.<workers-subdomain>.workers.dev/mcp' \
  --bearer-token-env-var DRL_MCP_TOKEN
~~~

**Recommended operations** — log redacted error counts and latency with [readers and expiry]. Alert [on-call] on failed authenticated ping or wrong revision. On regression restore [last good Worker version] after checking content rights and secret validity, rerun the checks below and save results. Monitoring and rollback outcomes remain unverified.

## 3. Verification evidence

Observed 2026-12-20 UTC in this Codex session through lab_wiki_cloudflare with configured access. [Client build], [test identity], [exact endpoint], [fresh-session trace] and [durable evidence link] remain open. Expected results come from the [Worker tests](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/mcp/cloudflare/worker.test.mjs).

| Check | Expected → observed | Remaining evidence |
|---|---|---|
| Connect | Responsive wiki → calls returned revision 5019c9fde2edea896f5fb383772841d94894c96c | Save initialization, protocol, URL and deployment mapping in a clean session. |
| Discover | Three read tools → all three present and callable | Export tools/list and compare complete schemas, annotations and absence of extra actions. |
| Call | search_wiki(query="throughput", limit=1) → [expected concept](https://github.com/Device-Research-Lab/Knowledge_repo_test/blob/5019c9fde2edea896f5fb383772841d94894c96c/wiki/concepts/throughput.md) | get_page(path="wiki/index.md") and get_source(identifier="10.21105/joss.00861") also returned the expected index and sources/umap.json at the same SHA. |
| Restrict | limit=21 → rejected with allowed range 1–20 | Input validation only. With authorized test profiles capture missing and invalid token → 401, valid test credential with disallowed Origin → 403 and no returned content. These deployed denial checks remain unverified. |

The separate lab_literature_wiki_mcp connection returned 2421541fc3ce5aa957baa24e0e47855127baadd7 for the same search. Confirm which connection to distribute before cutover.

## 4. Intake and decision

[Lab intake URL] → [assigned reviewers] → [approval steps and tracker ID]. Attach this record, sanitized client traces, deployment run and control decisions. Ask for a dated disposition covering the reader group, shared-token exception if applicable, host and exact release. Record [decision link], [conditions] and [expiry]. No evidence establishes a ChatGPT workspace rollout. Confirm the client and auth route separately if requested.

## 5. After approval

[Service owner] reruns the documented workflow for reviewed content updates and checks the returned SHA. Proposed renewed review covers new data classes, changed readership, writes, auth changes and hosting moves. Confirm [actual triggers], [review cadence] and [revocation contact] before handoff.
