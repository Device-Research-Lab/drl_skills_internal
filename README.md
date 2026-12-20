# Device Research Lab skills

Install **drl-lab-skills** from the **drl-skills-internal** marketplace using the instructions for your client.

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

Start a new Claude Code session to load the plugin.

### Codex

```sh
codex plugin marketplace add https://github.com/Device-Research-Lab/drl_skills_internal.git
codex plugin add drl-lab-skills@drl-skills-internal
```

Start a new Codex task to load the plugin.
