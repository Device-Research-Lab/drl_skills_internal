# Device Research Lab internal skills

[Host and submit MCP servers](host-and-submit-mcp-servers/SKILL.md) guides engineers through deployment, client verification and review. The [knowledge base example](host-and-submit-mcp-servers/references/knowledge-base-test.md) distinguishes verified results from pending decisions. This draft does not grant deployment or publication approval.

## Install

Download the ZIP for your client using GitHub’s **Download raw file** button. Keep the archive intact.

- [ChatGPT plugin](dist/drl-mcp-operations-chatgpt.zip) — open Plugins and upload the ZIP using [OpenAI’s instructions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).
- [Claude skill](dist/host-and-submit-mcp-servers.zip) — use Plugins → Add → Upload plugin or the [Skills upload option](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Use an authorized workspace for internal material. These packages contain instructions and an example. They provide no credentials or live server connections.

Try asking “Use host-and-submit-mcp-servers to draft a review packet for the knowledge base test. Flag missing evidence and take no external actions.”

## Update

Edit the source skill and its references, then run `python3 package_skills.py` from the repository root. Commit both rebuilt archives with the source changes.
