#!/usr/bin/env bash
# Один раз на машину: MPFB (MakeHuman для Blender, код GPL) и ассеты MakeHuman (CC0).
# Linux/macOS. На Windows — те же два архива: MPFB ставится через Edit → Preferences → Get Extensions →
# Install from Disk, ассеты распаковать в папку, которую покажет Blender в
# bpy.utils.extension_path_user("bl_ext.user_default.mpfb") + "/data".
set -euo pipefail
B=${BLENDER:-blender}
TMP=$(mktemp -d)
curl -sL -o "$TMP/mpfb.zip" "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip"
curl -sL -o "$TMP/sys.zip" "https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip"
curl -sL -o "$TMP/face.zip" "https://files.makehumancommunity.org/functional/faceunits01.zip"
EXT=$("$B" -b --python-expr 'import bpy;print("EXT="+bpy.utils.user_resource("EXTENSIONS"))' 2>/dev/null | sed -n 's/^EXT=//p')
mkdir -p "$EXT/user_default" && rm -rf "$EXT/user_default/mpfb" && mkdir "$EXT/user_default/mpfb"
unzip -q "$TMP/mpfb.zip" -d "$EXT/user_default/mpfb"
DATA=$("$B" -b --python-expr 'import bpy;bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb");print("DATA="+bpy.utils.extension_path_user("bl_ext.user_default.mpfb",create=True))' 2>/dev/null | sed -n 's/^DATA=//p')/data
mkdir -p "$DATA" && unzip -q -o "$TMP/sys.zip" -d "$DATA" && unzip -q -o "$TMP/face.zip" -d "$DATA"
rm -rf "$TMP"
echo "MPFB: $EXT/user_default/mpfb"
echo "Ассеты: $DATA"
