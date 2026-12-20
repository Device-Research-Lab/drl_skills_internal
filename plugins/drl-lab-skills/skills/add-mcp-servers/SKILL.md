---
name: add-mcp-servers
description: Add, update, verify or troubleshoot an existing MCP server in Codex or Claude Code. Use for the DRL knowledge base, remote HTTP servers and local stdio tools. For hosting or deployment use host-and-submit-mcp-servers.
---

# Add MCP servers to Codex and Claude Code

Configure only the requested client(s) on the machine where they run. If this is a hosted chat without access to that machine, provide the commands and label them unexecuted. Installing the skills plugin alone does not register a server.

## Choose a connection

Identify the client, alias, trusted endpoint or launch command, authentication method and scope. Use the wiki details below when asked for the DRL knowledge base. For another server, get the exact details from its operator or documentation. Ask for missing nonsecret details only. Never derive a trusted endpoint from a naming pattern alone.

- Check the installed CLI version and `mcp add --help`. Inspect existing connections by alias and URL, including project and managed entries. Filter diagnostics locally to avoid displaying headers, tokens or full configuration files. Claude's `mcp list` can contact other configured servers.
- Reuse a matching entry. If an existing alias points elsewhere, clarify before replacing it. When migrating the same endpoint, retain its alias, scope and unrelated options. Change only the relevant credential reference after checking the intended endpoint. Respect managed restrictions.
- The wiki registration commands work in zsh, Bash and PowerShell. Codex CLI registration applies to the current user profile. Claude Code uses `--scope user` across projects here. Choose `--scope local` for one private project. Use Claude's shared project scope or a trusted Codex project configuration only when requested. Avoid committing credentials.

## DRL knowledge base

Use the [wiki runbook](https://github.com/Device-Research-Lab/Knowledge_repo_test/tree/work/mcp/cloudflare). Readers sign in with an active Device-Research-Lab GitHub account. No local credential setup is needed. Use OAuth without adding custom headers. Reuse a working OAuth entry for this exact URL. If migrating an older entry, verify the OAuth connection before removing the obsolete entry with the user's authorization.

### Codex

~~~sh
codex mcp add lab-wiki-oauth --url https://lab-literature-wiki-mcp.drlab-mit.workers.dev/mcp
~~~

Complete browser sign-in if prompted. If already registered but signed out, run `codex mcp login lab-wiki-oauth`.

### Claude Code

~~~sh
claude mcp add --scope user --transport http lab-wiki-oauth https://lab-literature-wiki-mcp.drlab-mit.workers.dev/mcp
~~~

Open `/mcp`, select the server and authenticate.

### Consent

Check the requesting client and return address. For a local CLI, expect a loopback address. Confirm the issuer is `https://drl-mcp-auth-1504794036.drlab-mit.workers.dev`. Let the user choose **Continue with GitHub** and approve DRL MCP. GitHub’s `read:org` permission checks membership. The client receives `wiki:read` access. Keep callback URLs, codes and credentials out of chat.

## Other servers

Follow the [Codex MCP guide](https://developers.openai.com/codex/mcp/) and [Claude Code MCP guide](https://code.claude.com/docs/en/mcp). Replace placeholders before running. Use each operator’s documented authentication method. DRL grants are scoped to one resource.

~~~sh
codex mcp add <alias> --url <https-endpoint>
claude mcp add --scope local --transport http <alias> <https-endpoint>
~~~

For OAuth use `codex mcp login <alias>` if needed or select the server in Claude Code's `/mcp` and authenticate. Let the user complete browser authorization. Check requested scopes.

For local stdio, verify the executable source, arguments, permissions and runtime first. Starting a server runs its code locally. Prefer a reviewed, pinned installation.

~~~sh
codex mcp add <alias> -- <absolute-executable> <args>
claude mcp add --scope local --transport stdio <alias> -- <absolute-executable> <args>
~~~

## Verify and report

1. Start a fresh session for each requested client. Use `/mcp` to check the selected connection and discovered tools. Confirm actual connectivity separately from a saved configuration.
2. For the wiki expect `search_wiki`, `get_page` and `get_source`. Ask the client to call this connection's `search_wiki` with query `throughput` and limit 1. Expect `wiki/concepts/throughput.md` and a revision. For other servers choose a harmless documented read. Avoid write tests without authorization.
3. On 401 check OAuth sign-in and reauthenticate. On 403 check active membership, scope and allowed origin. On 404 verify the exact host and path. For missing tools check alias collisions, scope, trust and session restart. Never send credentials to a guessed alternative host.
4. Report client, scope, alias, sanitized endpoint, change made, discovery and lookup outcomes and any remaining manual sign-in. Redact secrets. If rollback is requested, restore previous settings or remove only the new entry with `codex mcp remove <alias>` or `claude mcp remove --scope <original-scope> <alias>`. Leave other clients and the deployment untouched.
