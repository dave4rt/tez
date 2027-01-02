#!/bin/bash
# bash new.sh <project folder>: copy this template and give it node_modules (reuses /opt/remotion-base when the environment has it)
set -e; T="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$1"; cp -r "$T"/. "$1"/; chmod -R u+w "$1"; cd "$1"; mkdir -p out
if [ -d /opt/remotion-base/node_modules/three ]; then ln -sfn /opt/remotion-base/node_modules node_modules; else npm install --no-audit --no-fund >/dev/null; npx remotion browser ensure >/dev/null; fi
echo "project ready: $1"
