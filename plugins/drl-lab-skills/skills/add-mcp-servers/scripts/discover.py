"""List DRL reader manifests via GitHub. No connections to MCP servers."""
import argparse
import json
import re
import subprocess
import sys
from urllib.parse import urlsplit

ORG = "Device-Research-Lab"
TOPIC = "mcp-server"


def api(path, *options):
    return json.loads(subprocess.check_output(
        ["gh", "api", "--hostname", "github.com", path, *options], timeout=60
    ))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate(data):
    keys = {"version", "name", "description", "alias", "transport", "url",
            "auth", "tools", "verification"}
    require(isinstance(data, dict) and set(data) == keys, "unexpected fields")
    require(data["version"] == 1 and data["transport"] == "streamable-http", "unsupported format")
    for field in ("name", "description", "alias"):
        value = data[field]
        require(isinstance(value, str) and value.strip() and value.isprintable(), field)
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", data["alias"]), "invalid alias")
    auth = data["auth"]
    require(isinstance(auth, dict) and set(auth) == {"type", "issuer", "scopes"}
            and auth["type"] == "oauth", "expected OAuth")
    for url in (data["url"], auth["issuer"]):
        require(isinstance(url, str) and url.isascii() and url.isprintable(), "invalid URL")
        parsed = urlsplit(url)
        require(parsed.scheme == "https" and parsed.hostname and parsed.username is None
                and not parsed.query and not parsed.fragment and " " not in url
                and chr(92) not in url and parsed.port != 0, "expected clean HTTPS URL")
    for names in (auth["scopes"], data["tools"]):
        require(isinstance(names, list) and names and all(
            isinstance(n, str) and re.fullmatch(r"[A-Za-z0-9_.:-]+", n) for n in names
        ) and len(set(names)) == len(names), "invalid scopes or tools")
    test = data["verification"]
    require(isinstance(test, dict) and set(test) == {"tool", "arguments"}
            and test["tool"] in data["tools"] and isinstance(test["arguments"], dict),
            "invalid verification")
    return data


def discover():
    pages = api(f"orgs/{ORG}/repos?per_page=100", "--paginate", "--slurp")
    results = []
    for repo in sorted((r for page in pages for r in page), key=lambda r: r["name"]):
        if (repo["owner"]["login"].lower() != ORG.lower() or repo["archived"]
                or repo["fork"] or repo.get("disabled") or TOPIC not in repo["topics"]):
            continue
        name = repo["full_name"]
        try:
            data = api(f"repos/{name}/contents/mcp.json", "-H", "Accept: application/vnd.github.raw+json")
            results.append({"repository": name, "manifest": validate(data)})
        except (ValueError, TypeError, subprocess.SubprocessError) as exc:
            print(f"Skipped {name}: {exc}", file=sys.stderr)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=argparse.FileType("r"), help="validate one local manifest offline")
    args = parser.parse_args()
    if args.check:
        validate(json.load(args.check))
        print("Valid MCP manifest")
    else:
        print(json.dumps(discover(), indent=2))
