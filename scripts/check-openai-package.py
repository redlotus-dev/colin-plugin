"""Checks plugin.json and mcp.json against OpenAI's public-submission limits
(https://developers.openai.com/plugins/deploy/submission)."""
import json
import re
import struct
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


plugin = json.loads((root / "plugin.json").read_text())
mcp = json.loads((root / "mcp.json").read_text())
claude = json.loads((root / ".claude-plugin/plugin.json").read_text())

check(plugin["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "plugin.json $schema")
check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", plugin["name"]) and len(plugin["name"]) <= 64, "name")
check(re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"]), "version is not semver")
check(plugin["version"] == claude["version"], "version differs from .claude-plugin/plugin.json")
check(len(plugin.get("keywords", [])) <= 25, "more than 25 keywords")

oa = plugin["extensions"]["com.openai"]
ui = oa["interface"]
for field, limit in {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}.items():
    check(0 < len(ui.get(field, "")) <= limit, f"interface.{field} missing or over {limit} characters ({len(ui.get(field, ''))})")
check(ui.get("category"), "interface.category missing")
for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
    check(ui.get(field, "").startswith("https://"), f"interface.{field} must be HTTPS")
prompts = ui.get("defaultPrompt", [])
check(len(prompts) <= 3 and len(set(prompts)) == len(prompts), "defaultPrompt: at most 3, unique")
check(all(len(p) <= 128 and "@" not in p for p in prompts), "defaultPrompt over 128 characters or with an @mention")
for field in ("brandColor", "brandColorDark"):
    check(re.fullmatch(r"#[0-9A-Fa-f]{6}", ui.get(field, "#000000")), f"interface.{field}")
for field in ("logo", "composerIcon", "logoDark", "composerIconDark"):
    path = ui.get(field)
    if not path:
        continue
    file = root / path
    check(path.startswith("./") and file.is_file(), f"interface.{field}: {path} missing")
    if file.suffix == ".png" and file.is_file():
        width, height = struct.unpack(">II", file.read_bytes()[16:24])
        check(width == height and 48 <= width <= 4096, f"{path} must be square, 48 to 4096 px ({width}x{height})")
        check(file.stat().st_size <= 5 * 1024 * 1024, f"{path} over 5 MiB")
check(ui.get("logo"), "interface.logo missing")

review = oa.get("review", {})
cases = review.get("test_cases", {})
positive, negative = cases.get("positive", []), cases.get("negative", [])
check(len(positive) == 5, f"{len(positive)} positive test cases, 5 required")
check(len(negative) == 3, f"{len(negative)} negative test cases, 3 required")
for case in positive:
    check(all(case.get(k) for k in ("description", "prompt", "tools_triggered", "expected_behavior")), f"positive case incomplete: {case.get('prompt')}")
for case in negative:
    check(all(case.get(k) for k in ("description", "prompt")), f"negative case incomplete: {case.get('prompt')}")
check("test_credentials" not in review and "reviewer_instructions" not in review, "credentials never go in the package")

publication = oa.get("publication", {})
check(publication.get("release_notes"), "publication.release_notes missing")
for locale, text in (publication.get("translations") or {}).items():
    check(len(text.get("subtitle") or "") <= 30 and "\n" not in (text.get("subtitle") or ""), f"{locale} subtitle over 30 characters or multi-line")
    check(len(text.get("description") or "") <= 4000, f"{locale} description over 4000 characters")

servers = mcp["mcpServers"]
check(mcp["$schema"] == "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "mcp.json $schema")
check(len(servers) == 1, "exactly one MCP server")
for name, server in servers.items():
    check(server["type"] == "streamable-http" and server["url"].startswith("https://"), f"{name}: streamable-http over HTTPS")
    check(not server.get("headers"), f"{name}: headers are not allowed")
    auth = server["extensions"]["com.openai"]["auth"]
    check(auth["type"] == "oauth", f"{name}: auth.type")
    check(auth["client"] == {"mode": "dcr"}, f"{name}: client.mode dcr holds only mode")
    for field in ("authorizationUrl", "tokenUrl", "registrationUrl"):
        check(auth.get(field, "").startswith("https://"), f"{name}: auth.{field} must be HTTPS")

if errors:
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("OpenAI package OK")
