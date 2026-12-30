#!/bin/bash
# Only for a NEW body, outfit or face set: MakeHuman base + system assets (CC0, 280 MB) and Blender 4.2
set -e; D="$(cd "$(dirname "$0")/.." && pwd)/assets"; mkdir -p "$D"; cd "$D"
[ -d mh ] || git clone -q --depth 1 --filter=blob:none --sparse https://github.com/makehumancommunity/makehuman mh
git -C mh sparse-checkout set --no-cone '/makehuman/data/3dobjs/base.obj' '/makehuman/data/rigs/*' '/makehuman/data/eyes/*' '/makehuman/data/targets/macrodetails/*'
[ -d mhpack ] || { curl -sSL -o p.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip; unzip -q p.zip -d mhpack; rm p.zip; }
command -v blender >/dev/null || { mkdir -p /opt/blender && curl -sSL https://download.blender.org/release/Blender4.2/blender-4.2.5-linux-x64.tar.xz | tar -xJ -C /opt/blender --strip-components=1 && ln -sf /opt/blender/blender /usr/local/bin/blender; }
echo ready
