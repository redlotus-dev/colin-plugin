#!/bin/sh
# Builds the ZIP uploaded at https://platform.openai.com/plugins: the root
# plugin.json and mcp.json (Agent Plugins format), the skills and the assets.
# The Claude files (.claude-plugin/, .mcp.json) stay out.
set -eu
cd "$(dirname "$0")/.."
python3 scripts/check-openai-package.py
version=$(python3 -c 'import json; print(json.load(open("plugin.json"))["version"])')
mkdir -p dist
out="dist/colin-openai-$version.zip"
rm -f "$out"
zip -qrX "$out" plugin.json mcp.json skills assets/logo.png -x '*.DS_Store'
echo "$out"
