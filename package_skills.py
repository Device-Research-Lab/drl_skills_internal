"""Build a ChatGPT plugin and individual Claude uploads from the same sources."""
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
out = root / "dist"
out.mkdir(exist_ok=True)
base = root / "plugins" / "drl-mcp-operations"
manifest = (base / "plugin.json").read_bytes()
plugin = json.loads(manifest)
claude = json.loads((base / ".claude-plugin/plugin.json").read_text())
if any(plugin[key] != claude[key] for key in ("name", "version", "description")):
    raise ValueError("Plugin manifests disagree")
files = {"plugin.json": manifest}


def package(name, entries):
    path = out / (name + ".zip")
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        for entry, data in entries.items():
            archive.writestr(entry, data)
    with ZipFile(path) as archive:
        if archive.testzip() or any(archive.read(k) != v for k, v in entries.items()):
            raise ValueError(path)
    print(path.name, *entries, sep="\n  ")


skills = sorted((base / "skills").glob("*/SKILL.md"))
if not skills:
    raise SystemExit("No skills found")
for skill in skills:
    folder = skill.parent
    if f"name: {folder.name}" not in skill.read_text().split("---", 2)[1].splitlines():
        raise ValueError(f"Check skill name in {skill}")
    sources = [skill, *sorted((folder / "references").rglob("*.md"))]
    entries = {p.relative_to(base / "skills").as_posix(): p.read_bytes() for p in sources}
    package(folder.name, entries)
    files.update({"skills/" + k: v for k, v in entries.items()})
package(plugin["name"] + "-chatgpt", files)
