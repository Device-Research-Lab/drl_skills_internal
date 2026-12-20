# Device Research Lab skills

Install **drl-lab-skills** from GitHub for shared lab workflows. The plugin includes [Add MCP servers](plugins/drl-lab-skills/skills/add-mcp-servers/SKILL.md) for Codex and Claude Code, plus [Host and submit MCP servers](plugins/drl-lab-skills/skills/host-and-submit-mcp-servers/SKILL.md) with a [knowledge base example](plugins/drl-lab-skills/skills/host-and-submit-mcp-servers/references/knowledge-base-test.md). The plugin contains instructions and examples. It grants no credentials, server access or deployment approval.

**Marketplace URL** — copy this repository URL when prompted.

```text
https://github.com/Device-Research-Lab/drl_skills_internal
```

**Already installed an earlier version?** Refresh the marketplace, install `drl-lab-skills` and disable the previous MCP-only plugin to avoid duplicate skills.

## Claude

1. Open [Plugins](https://claude.ai/plugins) and choose **Add → Add marketplace → Add from a repository**.
2. Paste the marketplace URL above and add it.
3. Find **drl-lab-skills** in **drl-skills-internal**, install it and check that it is enabled.

This [personal marketplace](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) works where your organization allows it. If the repository is blocked, ask your admin to allow it. Claude’s separate [organization sync](https://support.claude.com/en/articles/13837433-manage-plugins-for-your-organization) requires a private or internal GitHub repository. This repository is public.

## ChatGPT

**Lab members** — open Plugins in your lab workspace, search for **drl-lab-skills** and select **Install**. If missing, check the workspace and ask an admin to complete the one-time import below.

**Workspace admin** — in a workspace with [GitHub marketplace import](https://developers.openai.com/codex/enterprise/plugin-management), open **Admin → Plugins → Add → Import marketplace**.

1. Paste the marketplace URL into **Source**. Leave **Path** empty. Use **main** for ongoing updates.
2. Choose **Import marketplace** and authorize GitHub if prompted.
3. Review **Import results** and verify that **drl-lab-skills** is available for lab members. New marketplaces sync daily. To refresh earlier, use **Admin → Plugins → Marketplaces → Sync now**.

## Command-line installs

### Claude Code

```sh
claude plugin marketplace add https://github.com/Device-Research-Lab/drl_skills_internal.git
claude plugin install drl-lab-skills@drl-skills-internal
```

Start a new session and invoke `/drl-lab-skills:add-mcp-servers` or `/drl-lab-skills:host-and-submit-mcp-servers`.

### Codex

```sh
codex plugin marketplace add https://github.com/Device-Research-Lab/drl_skills_internal.git
codex plugin add drl-lab-skills@drl-skills-internal
```

Start a new task and invoke `$add-mcp-servers` or `$host-and-submit-mcp-servers`.

## Connect the lab wiki

Make `DRL_MCP_TOKEN` available through your secret manager in the client launch environment. Start a fresh session and ask the following.

> Use add-mcp-servers to connect this client to the DRL knowledge base. Reuse any existing connection and verify it with a read-only search for throughput.

The skill can also configure other trusted HTTP and local stdio servers. Keep tokens out of chat.

## Verify the installation

Try this in a fresh chat with the plugin enabled.

> Use host-and-submit-mcp-servers to draft a review packet from the bundled knowledge base example. Flag missing evidence and take no external actions.

Look for the wiki example and separate findings for client verification and service approval.

## ZIP fallback and maintenance

If your account allows file uploads but lacks marketplace access, download the [ChatGPT plugin](dist/drl-lab-skills-chatgpt.zip) or the individual Claude skills [Add MCP servers](dist/add-mcp-servers.zip) and [Host and submit MCP servers](dist/host-and-submit-mcp-servers.zip) and upload it through Plugins.

Both catalogs point to [one plugin directory](plugins/drl-lab-skills). Edit its skills there. For a release, bump the version in both `plugin.json` and `.claude-plugin/plugin.json` inside that directory. From the repository root run the following and commit the updated packages with the source.

```sh
claude plugin validate --strict .
claude plugin validate --strict plugins/drl-lab-skills
python3 package_skills.py
```
