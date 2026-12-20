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

Use the [wiki connection instructions](https://github.com/Device-Research-Lab/Knowledge_repo_test/tree/work/mcp/cloudflare) and the existing endpoint below. The shared read token grants access to every participating server. Only send it to a verified DRL endpoint explicitly using this credential. Never use Cloudflare deployment credentials.

## Set DRL_MCP_TOKEN

Read [Token setup for macOS, Windows and Linux](references/token-setup.md) before configuring credentials. Choose the user's OS, shell and launch method. For one session use a hidden prompt. For persistence prefer macOS Keychain, Windows DPAPI or Linux Secret Service and load the value at client startup. For macOS Dock launches see the separate login instructions. A terminal export only reaches processes launched from that environment.

Have the authorized reader enter the token locally. GitHub Actions secrets are unavailable to local clients. Never ask for the token in chat, print it or place the value in settings, shell history or repository files. Use the presence checks in the guide. If missing, register the variable reference and leave authenticated verification pending. Get authorization before changing startup files or broadly sharing a variable with other apps.

## Register the wiki

### Codex

~~~sh
codex mcp add lab-wiki-cloudflare --url https://lab-literature-wiki-mcp.drlab-mit.workers.dev/mcp --bearer-token-env-var DRL_MCP_TOKEN
~~~

For an existing wiki connection referencing `LAB_WIKI_MCP_TOKEN`, update its `bearer_token_env_var` to `"DRL_MCP_TOKEN"` in the active server table. Preserve the URL and other settings.

### Claude Code

~~~sh
claude mcp add --scope user --transport http lab-wiki-cloudflare https://lab-literature-wiki-mcp.drlab-mit.workers.dev/mcp --header 'Authorization: Bearer ${DRL_MCP_TOKEN}'
~~~

Keep the single quotes so the shell passes the literal placeholder. Claude Code expands it when connecting. For an existing entry update only the Authorization header reference in the original scope. Avoid exposing the prior value in diffs or logs.

## Other servers

Follow the [Codex MCP guide](https://developers.openai.com/codex/mcp/) and [Claude Code MCP guide](https://code.claude.com/docs/en/mcp). Replace placeholders before running. For bearer authentication adapt the examples above using a dedicated variable for that service. For OAuth or anonymous HTTP omit the bearer options entirely.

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
3. On 401 check the client environment, token rotation or OAuth session. On 403 check access policy. On 404 verify the exact host and path. For missing tools check alias collisions, scope, trust and session restart. Never send credentials to a guessed alternative host.
4. Report client, scope, alias, sanitized endpoint, change made, discovery and lookup outcomes and any remaining manual sign-in. Redact secrets. If rollback is requested, restore previous settings or remove only the new entry with `codex mcp remove <alias>` or `claude mcp remove --scope <original-scope> <alias>`. Leave other clients and the deployment untouched.
