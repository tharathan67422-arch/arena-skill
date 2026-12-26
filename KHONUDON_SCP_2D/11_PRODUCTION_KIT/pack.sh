#!/bin/bash
# แพ็กชุดผลิตเป็น zip: pack.sh <ไฟล์ปลายทาง.zip>   (คลังเสียงไม่ได้เก็บใน repo จึงดึงจากปลั๊กอิน)
set -e
cd "$(dirname "$0")"; W=$(mktemp -d)/KHONUDON_KIT; mkdir -p "$W/rules" "$W/ep04"; O=$(realpath -m "$1")
cp -r MASTER_COMMAND.md PRODUCTION_GUIDE.md ASSETS_SHEET.jpg kit.py engine episode "$W/"
cp ../CLAUDE.md ../00_BIBLE/*CANON.md ../00_BIBLE/SCP_FAMOUS_PLAN.md ../00_BIBLE/HANDS_SHEET.jpg "$W/rules/"
cp ../01_SCRIPT/EP04_*.md ../08_ENGINE/EP04/script.py ../10_YOUTUBE/EP04_YOUTUBE.md "$W/ep04/"
cp -r ../08_ENGINE/EP04/{shots,cues.py,reel_cues.py,thumb.js,README.md} "$W/ep04/"; mkdir -p "$W/ep04/v"; ffmpeg -y -loglevel error -i "$(ls ../06_AUDIO/VOICE_EDIT/EP03_B1b_V03_*.wav | head -1)" -ar 48000 "$W/ep04/v/T2_0.wav"
mkdir -p "$W/examples"; cp ../08_ENGINE/EP03/s_*.js ../08_ENGINE/EP03/mix.py ../08_ENGINE/EP03/reel.py ../08_ENGINE/EP03/thumb2.js "$W/examples/"
L=$(ls -d ~/.claude/plugins/synced/*/legendblock-sound-library/skills/legendblock-sound-library 2>/dev/null | head -1); [ -n "$L" ] && cp -r "$L/sfx" "$W/" && cp "$L/SOUNDS.md" "$W/sfx/"
find "$W" -name __pycache__ -prune -exec rm -rf {} +
(cd "$W/.." && python3 -c "import shutil,sys;shutil.make_archive(sys.argv[1][:-4],'zip','.','KHONUDON_KIT')" "$O"); ls -la "$O"
