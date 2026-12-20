---
name: add-mcp-servers
description: Add, update, verify or troubleshoot one or more existing MCP servers in Codex or Claude Code. Ask which servers to install when unspecified. Supports remote HTTP and local stdio. For hosting or deployment use host-and-submit-mcp-servers.
---

# Add MCP servers to Codex and Claude Code

Configure only the requested client(s) on the machine where they run. If this is a hosted chat without access to that machine, provide the commands and label them unexecuted. Installing the skills plugin alone does not register a server.

## Choose servers before installing

1. Use the user's explicit selection if they named servers or supplied unambiguous connection details. Otherwise ask “Which MCP servers would you like to install?” If the client is unclear, ask which client to configure in the same question.
2. When a trusted directory or operator documentation is available for the user's organization or project, offer the server names and short descriptions from that source. Allow multiple choices and custom servers. If no list is available, ask for names or documentation. Accept “all” only when the set is clear.
3. Wait for a selection before changing configuration, launching servers or starting sign-in. Never infer a choice from ordering, existing registrations or a preselected option.
4. Resolve each selected server at installation time using the user's explicit connection details, trusted configuration or current operator documentation. Identify the alias, endpoint or launch command, authentication method and scope. If a name is ambiguous or details are missing, ask for the missing nonsecret information. Never guess a URL from a naming pattern or reuse another server’s credentials.

## Check existing connections

- Check the installed CLI version and `mcp add --help`. Inspect existing connections by alias and URL, including project and managed entries. Filter diagnostics locally to avoid displaying headers, tokens or full configuration files. Claude's `mcp list` can contact other configured servers.
- Reuse a matching entry. If an existing alias points elsewhere, clarify before replacing it. When migrating the same endpoint, retain its alias, scope and unrelated options. Change only the relevant credential reference after checking the intended endpoint. Respect managed restrictions.
- Codex CLI registration applies to the current user profile. For Claude Code, use `--scope user` when the user wants access across projects. Choose `--scope local` for one private project. Use Claude's shared project scope or a trusted Codex project configuration only when requested. Avoid committing credentials.

## Register each selection

Verify the issuer, requested scope, client and return address before authorization. Expect a loopback return address for a local CLI. Keep credentials, callback URLs and codes out of chat. If authorization for one server is pending, continue independent checks for the others.

Check the requested client’s MCP documentation and installed CLI help. Replace placeholders before running. Use each operator’s documented authentication method.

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
2. For each selected server, compare discovered tools with the operator’s documentation. Run its documented read-only test through that connection and check the result. If no test is listed, choose a harmless documented read. Report any untested connection separately.
3. On 401 check OAuth sign-in and reauthenticate. On 403 check active membership, scope and allowed origin. On 404 verify the exact host and path. For missing tools check alias collisions, scope, trust and session restart. Never send credentials to a guessed alternative host.
4. Report client, scope, alias, sanitized endpoint, change made, discovery and lookup outcomes and any remaining manual sign-in. Redact secrets. If rollback is requested, restore previous settings or remove only the new entry with `codex mcp remove <alias>` or `claude mcp remove --scope <original-scope> <alias>`. Leave other clients and the deployment untouched.
