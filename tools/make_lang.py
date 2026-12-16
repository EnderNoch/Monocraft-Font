#!/usr/bin/env python3
"""Write pack/assets/minecraft/lang/*.json: every vanilla string with "..." spelled with "…" instead.

Monocraft gives each dot a full letter's width, so "..." comes out three cells wide with gaps,
while the single "…" character fits in one cell. Polish already uses "…"; English and most other
languages use three dots. Only the changed strings are written, so the pack overrides nothing else.

Usage: tools/make_lang.py [MODRINTH_META_DIR]
The game files come from the Modrinth App's copy of Minecraft (en_us lives in the client jar,
every other language in the asset index).
"""
import json
import sys
import zipfile
from pathlib import Path

GAME_VERSION = "26.4"
LOADER_VERSION = "0.20.1"

meta = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Library/Application Support/ModrinthApp/meta")
out = Path(__file__).resolve().parent.parent / "pack/assets/minecraft/lang"

version_dir = meta / "versions" / f"{GAME_VERSION}-{LOADER_VERSION}"
version = json.loads((version_dir / f"{GAME_VERSION}-{LOADER_VERSION}.json").read_text())
index = json.loads((meta / "assets/indexes" / f"{version['assetIndex']['id']}.json").read_text())["objects"]

languages = {}
with zipfile.ZipFile(version_dir / f"{GAME_VERSION}-{LOADER_VERSION}.jar") as jar:
    languages["en_us"] = json.loads(jar.read("assets/minecraft/lang/en_us.json"))
for name, entry in index.items():
    if name.startswith("minecraft/lang/") and name.endswith(".json"):
        digest = entry["hash"]
        languages[Path(name).stem] = json.loads((meta / "assets/objects" / digest[:2] / digest).read_text(encoding="utf-8"))

for old in out.glob("*.json"):
    old.unlink()
out.mkdir(parents=True, exist_ok=True)

total = 0
for code, strings in sorted(languages.items()):
    changed = {key: text.replace("...", "…") for key, text in strings.items() if "..." in text}
    if changed:
        (out / f"{code}.json").write_text(json.dumps(changed, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
        total += len(changed)
print(f"{total} strings in {len(list(out.glob('*.json')))} of {len(languages)} languages")
