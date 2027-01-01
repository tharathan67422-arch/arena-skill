#!/usr/bin/env python3
"""ประกอบเอกสาร EP01 จาก ep01_voice.py + ep01_shots.py

รัน: python3 build.py
ถ้ามีไฟล์เสียงจริงใน 06_AUDIO/VOICE_EDIT/EP01_<LINE>.wav จะใช้ความยาวจริงแทนค่าประเมินให้อัตโนมัติ
"""
import csv, json, re, wave
from pathlib import Path
from ep01_voice import SCENES, BASE, EMO, lines
from ep01_shots import SHOTS
R = Path(__file__).resolve().parent.parent
CPS, DOTS, BREAK, GAP = 13.0, .5, .3, .3   # ค่าประเมิน: อักขระไทย/วินาที, "...", ขึ้นบรรทัด, ระหว่างท่อน
STYLE = "premium hand-drawn 2D cinematic horror anime, original mature character design, traditional 2D animation aesthetics, clean controlled dark line art, detailed hand-painted backgrounds, cinematic cel shading, deep atmospheric shadows, grounded Thai architecture, muted blue-gray and dark green palette, restrained emergency red highlights, subtle warm skin tones, dramatic rim lighting, painted atmospheric fog, controlled film grain, layered 2D environments, consistent anatomy, consistent character identity, mature psychological survival horror, high-quality cinematic composition, limited but intentional anime animation, 16:9 framing, no photorealistic skin, no plastic CGI appearance, no childish comedy proportions, no watermark, no random text. STYLE_CODE KHONUDON_SCP_2D_V1"
NEG = "photorealistic, 3d render, plastic skin, chibi, childish face, comedy deformation, oversaturated colors, extra fingers, extra limbs, duplicated characters, changing face, changing hairstyle, changing clothing, inconsistent anatomy, deformed hands, floating props, incorrect object placement, random letters, watermark, low quality, blurry face, excessive motion blur, camera distortion, unwanted morphing, identity change, uncontrolled flickering, background warping, rubber-like movement, broken perspective"
KEEP = "Maintain the exact same character identity, face, hairstyle, outfit, props and proportions as the reference image. Restrained realistic anime acting. No facial redesign, no unwanted morphing, no duplicated limbs, no background warping, no new objects."
DETAILED = [c[0] for c in SCENES if c[2] is None]  # ฉากที่แตกช็อตแล้ว
L = lines(); BY = {x["id"]: x for x in L}
SRC = lambda x: (x["reuse"] or x["id"]).split("#")[0]

def est(t):
    return len(re.sub(r"[\s.!?]", "", t))/CPS + DOTS*t.count("...") + BREAK*t.count("\n")
def wav(id):
    p = R/"06_AUDIO/VOICE_EDIT"/f"EP01_{id}.wav"
    if p.exists():
        with wave.open(str(p)) as w: return w.getnframes()/w.getframerate()
CUE = json.loads(p.read_text()) if (p := R/"06_AUDIO/VOICE_EDIT/cues.json").exists() else {}  # ความยาวจริงของแต่ละท่อน วัดตอนตัดเสียง
def segs(x):
    """ความยาวแต่ละท่อน: รวมช่องว่างระหว่างท่อนไว้ท้ายท่อน"""
    src = BY[SRC(x)]; e = [est(s) for s in x["seg"]]
    real = wav(src["id"])
    cue = CUE.get(src["id"])
    if real and cue: e = [cue[i] for i in ref(x["reuse"])[1]] if x["reuse"] else cue
    elif real:
        full = [est(s) for s in src["seg"]]; e = [s*real/(sum(full)+GAP*(len(full)-1)) for s in e]
    return [d + (GAP if i < len(e)-1 else x["pause"]) for i, d in enumerate(e)]
def ref(a):
    if "#" in a:
        i, n = a.split("#"); return BY[i], [int(n)-1]
    return BY[a], list(range(len(BY[a]["seg"])))
def tc(t, ms=False):
    if ms: return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round(t%1*1000))%1000:03d}"
    return f"{int(t//60):02d}:{t%60:04.1f}"
flat = lambda s: s.replace("\n", " ")

# ---------- เวลา + ตรวจความครบ ----------
used = []
for s in SHOTS:
    d = 0
    for a in s["audio"]:
        x, ix = ref(a); used += [(x["id"], i) for i in ix]; d += sum(segs(x)[i] for i in ix)
    s["dur"] = round((d + s["air"])*2)/2
want = [(x["id"], i) for x in L if x["sc"] in DETAILED for i in range(len(x["seg"]))]
assert used == want, ("เสียงกับช็อตไม่ครบหรือไม่เรียง", set(want) ^ set(used))
for x in L:
    if x["reuse"]:
        b, ix = ref(x["reuse"]); assert x["seg"] == [b["seg"][i] for i in ix] and x["v"] == b["v"], x["id"]
start, T = {}, 0
for sc, name, air, _ in SCENES:
    start[sc] = T; T0 = T
    if air is None:
        for s in SHOTS:
            if s["id"].startswith(sc): s["t"] = T; T += s["dur"]
    else: T += round(sum(sum(segs(x)) for x in L if x["sc"] == sc) + air)
END = T
measured = [x["id"] for x in L if wav(x["id"])]
basis = "ใช้ความยาวจากเสียงจริงทุกไฟล์" if len(measured) == sum(not x["reuse"] for x in L) else f"ใช้เสียงจริง {len(measured)} ไฟล์ ที่เหลือเป็นค่าประเมิน" if measured else "**ทุกเวลาเป็นค่าประเมินจากจำนวนตัวอักษร ยังไม่มีเสียงจริง**"
bounds = lambda i: (start[SCENES[i][0]], start[SCENES[i+1][0]] if i+1 < len(SCENES) else END)
HEAD = "<!-- สร้างโดย tools/build.py: แก้ที่ tools/ep01_voice.py หรือ tools/ep01_shots.py แล้วรันใหม่ -->\n"
def w(p, s): (R/p).parent.mkdir(parents=True, exist_ok=True); (R/p).write_text(s, encoding="utf-8")

# ---------- บทเต็ม ----------
o = [HEAD, "# EP01: บทเต็ม (Full Script)\n", f"ความยาวรวมประมาณ {tc(END)} · {basis}\n"]
for i, (sc, name, air, act) in enumerate(SCENES):
    a, b = bounds(i); o.append(f"\n## {sc}: {name}  ({tc(a)}-{tc(b)})\n\n*{act}*\n")
    for x in (x for x in L if x["sc"] == sc):
        o.append(f"\n**{BASE[x['v']][0]}** · {x['v']} · {x['emo']}\n\n" + "\n\n".join("> "+s.replace("\n", "  \n> ") for s in x["seg"]) + f"\n\n[หยุด {x['pause']} วินาที]\n")
w("01_SCRIPT/EP01_FULL_SCRIPT.md", "".join(o))

# ---------- บทเสียง AI Studio ----------
new = [x for x in L if not x["reuse"]]
o = [HEAD, f"""# EP01: บทเสียงสำหรับ Google AI Studio

ต้องอัด **{len(new)} ไฟล์** · ใช้ซ้ำ {len(L)-len(new)} จุด · {basis}

1. ใช้โหมดพูดคนเดียว เลือกเสียงหนึ่งเสียงต่อหนึ่ง VOICE ID แล้วจดชื่อเสียงไว้ในตารางข้างล่าง ใช้เสียงเดิมทั้งตอน
2. วาง **STYLE** ในช่องกำกับเสียง และวาง **TEXT TO SPEAK** ในช่องบท ไม่ต้องวางรหัสไฟล์
3. อัดทีละ VOICE ID ให้จบก่อนเปลี่ยนตัวละคร น้ำเสียงจะนิ่งกว่า
4. บรรทัดว่างใน TEXT คือจุดแบ่งท่อน ช็อตจะอ้างเป็น `#1 #2 #3`
5. วางไฟล์ที่ตัดแล้วใน `06_AUDIO/VOICE_EDIT/` แล้วรัน `python3 tools/build.py` เวลาทุกตารางจะเปลี่ยนตามเสียงจริง

| VOICE ID | ตัวละคร | จำนวนไฟล์ | ชื่อเสียงที่เลือก (กรอกเอง) |
|---|---|---|---|
"""]
for v, (n, _) in BASE.items(): o.append(f"| {v} | {n} | {sum(x['v']==v for x in new)} | |\n")
for sc, name, *_ in SCENES:
    o.append(f"\n---\n\n# {sc}: {name}\n")
    for x in (x for x in L if x["sc"] == sc):
        o.append(f"\n## {x['id']}\n\nVOICE: {x['v']} {BASE[x['v']][0]} · EMOTION: {x['emo']}\n\n")
        if x["reuse"]:
            o.append(f"**ไม่ต้องอัดใหม่** ใช้ `EP01_{SRC(x)}.wav` {'ท่อน #'+x['reuse'].split('#')[1] if '#' in x['reuse'] else 'ทั้งไฟล์'} · บท: {flat(x['seg'][0])} · PAUSE AFTER {x['pause']} วินาที\n"); continue
        d = sum(segs(x))-x["pause"]
        o.append(f"STYLE / DELIVERY:\n```text\n{BASE[x['v']][1]} {EMO[x['emo']]} {x['dir']}\n```\nTEXT TO SPEAK:\n```text\n" + "\n\n".join(x["seg"]) + f"\n```\nTARGET DURATION: ประมาณ {d:.1f} วินาที · PAUSE AFTER: {x['pause']} วินาที\nFILE NAME: `EP01_{x['id']}.wav`\n")
w("01_SCRIPT/EP01_VOICE_PROMPTS.md", "".join(o))

# ---------- ชุดก๊อปวาง รวมหลายประโยคต่อไฟล์ ----------
from ep01_copy import BLOCKS
assert sorted(i for b in BLOCKS for i in b[3]) == sorted(x["id"] for x in new), "ชุดก๊อปวางไม่ครบทุกประโยค"
done = set(measured); left = [b for b in BLOCKS if not set(b[3]) <= done]
o = [HEAD, f"""# EP01: ชุดก๊อปวางสำหรับ Google AI Studio

ทั้งหมด {len(BLOCKS)} ชุด · เสร็จแล้ว {len(BLOCKS)-len(left)} · เหลือ {len(left)}

1. แต่ละชุดมี 2 กล่อง: กล่องแรกวางใน **Style** กล่องที่สองวางใน **ช่องข้อความ** แล้วกด **Run**
2. หนึ่งชุดได้หนึ่งไฟล์ ส่งไฟล์กลับมาพร้อมบอกเลขชุด ไม่ต้องตัดเอง
3. ตัวละครเดียวกันใช้เสียงเดิมทุกชุด และห้ามใช้เสียงซ้ำกันข้ามตัวละคร
"""]
for v, (n, _) in BASE.items():
    o.append(f"\n---\n\n# {v} {n}\n")
    for k, (t, bv, mood, ids) in enumerate(BLOCKS, 1):
        if bv != v: continue
        o.append(f"\n## ชุด {k}: {t}\n\n")
        if set(ids) <= done: o.append("เสร็จแล้ว ใช้เสียงเดียวกับไฟล์นี้ต่อทุกชุดของตัวละครนี้\n"); continue
        o.append(f"Style:\n```text\n{BASE[v][1]} {mood}\n```\nข้อความ:\n```text\n" + "\n\n".join(s for i in ids for s in BY[i]["seg"]) + "\n```\nไฟล์นี้จะถูกตัดเป็น: " + ", ".join(ids) + "\n")
w("01_SCRIPT/EP01_AISTUDIO_COPY.md", "".join(o))

# ---------- ช็อต ----------
def shot(s):
    A = [ref(a) for a in s["audio"]]
    say = lambda f: " / ".join(f"{BASE[x['v']][0]}: "+" ".join(flat(x["seg"][i]) for i in ix) for x, ix in A if f(x["v"])) or "ไม่มี"
    rows = [("SCENE", s["id"][:4]+": "+dict((c[0], c[1]) for c in SCENES)[s["id"][:4]]), ("TIME", f"{tc(s['t'])}-{tc(s['t']+s['dur'])}"), ("TARGET DURATION", f"{s['dur']} วินาที"),
     ("AUDIO ID", ", ".join(s["audio"]) or "ไม่มีเสียงพูด"), ("SCRIPT", s["note"]), ("NARRATION", say(lambda v: v == "N01")), ("DIALOGUE", say(lambda v: v != "N01")),
     ("EMOTION", s["emo"]), ("CHARACTER ID", s["chars"]), ("COSTUME STATE", s["cost"]), ("PROP ID", s["props"]), ("PROP POSITION", s["prop_pos"]), ("ENVIRONMENT ID", s["env"]), ("CREATURE LEVEL", s["cre"]),
     ("ASSET TYPE", s["asset"]), ("REFERENCE ASSET", s["ref"]), ("SHOT SIZE", s["size"]), ("CAMERA ANGLE", s["angle"]), ("CAMERA MOVEMENT", s["move"]), ("COMPOSITION", s["comp"]), ("CHARACTER POSITION", s["pos"]),
     ("CHARACTER ACTION", s["act"]), *([("ACTING BEATS", s["beats"])] if "beats" in s else []), ("BODY LANGUAGE", s["body"]), ("FACE EXPRESSION", s["face"]), ("EYE DIRECTION", s["eye"]), ("LIP SYNC", s["lip"]), ("LIGHTING", s["light"]), ("COLOR", s["color"]), ("VFX", s["vfx"]),
     ("SFX", s["sfx"]), ("MUSIC", s["music"]), ("AMBIENCE", s["amb"]), ("MIX PRIORITY", s["mix"]), ("CUT IN", s["cin"]), ("CUT OUT", s["cout"]), ("MOTION METHOD", s["meth"]), ("CONTINUITY CHECK", s["cont"]), ("PURPOSE", s["purpose"])]
    t = f"\n---\n\n## EP01_{s['id']}: {s['note']}\n\n| หัวข้อ | รายละเอียด |\n|---|---|\n" + "".join(f"| **{k}** | {v} |\n" for k, v in rows)
    return t + f"\nIMAGE PROMPT:\n```text\n{s['img']}, {STYLE}.\n```\nMOTION PROMPT:\n```text\n{KEEP}\n\n{s['mot']}\n\nCamera: {s['cam']}\nDuration: {s['dur']} seconds.\nSTYLE_CODE KHONUDON_SCP_2D_V1.\n```\nNEGATIVE PROMPT:\n```text\n{s['neg']}, {NEG}.\n```\n"
isnew = lambda s: s["asset"].split()[0] in ("NEW", "NEW_ANGLE") and "กราฟิก" not in s["asset"]
isai = lambda s: s["meth"].startswith("AI Motion")
for sc in DETAILED:
    q = [s for s in SHOTS if s["id"].startswith(sc)]; nm = [c[1] for c in SCENES if c[0] == sc][0]
    o = [HEAD, f"# {sc}: {nm}: Shot-by-Shot\n\n{len(q)} ช็อต · {sum(s['dur'] for s in q):.1f} วินาที · {basis}\n\n- ภาพ AI ใหม่ {sum(map(isnew,q))} · ช็อตที่ใช้ภาพเดิม {sum(s['asset'].startswith('REUSE') for s in q)} · กราฟิกตัวอักษร {sum('กราฟิก' in s['asset'] for s in q)}\n- ช็อตที่ใช้ AI Motion {sum(map(isai,q))} · ช็อตที่ขยับในโปรแกรมตัดต่อ {len(q)-sum(map(isai,q))}\n- ถ้าเครื่องมือวิดีโอให้ความยาวตายตัว ให้สร้างยาวกว่าเป้าแล้วตัดออก ห้ามยืดภาพ\n- ช็อตที่ใช้ภาพเดิมมี IMAGE PROMPT ไว้สำรองเท่านั้น ลองใช้ภาพเดิมก่อน\n"]
    w(f"07_SHOTS/{sc}_SHOTS.md", "".join(o + [shot(s) for s in q]))

# ---------- Timeline ----------
o = [HEAD, f"# EP01: Timeline ตัดต่อ\n\nความยาวรวม **{tc(END)}** · {basis}\n\n| ฉาก | ชื่อ | เริ่ม | จบ | ความยาว (วิ) |\n|---|---|---|---|---|\n"]
for i, c in enumerate(SCENES):
    a, b = bounds(i); o.append(f"| {c[0]} | {c[1]} | {tc(a)} | {tc(b)} | {b-a:.1f} |\n")
o.append(f"\nลงรายช็อตแล้ว: {', '.join(DETAILED)}{'' if len(DETAILED) == len(SCENES) else ' · ฉากที่เหลือลงรายเสียง เพราะยังไม่ได้แตกช็อต'}\n")
rows = []
for sc in DETAILED:
    o.append(f"\n## {sc}\n\n| เวลา | Shot | Audio | Visual | Motion | SFX | Cut ออก |\n|---|---|---|---|---|---|---|\n")
    for s in (s for s in SHOTS if s["id"].startswith(sc)):
        r = [f"{tc(s['t'])}-{tc(s['t']+s['dur'])}", s["id"][5:], "<br>".join(s["audio"]) or "-", f"{s['size']}: {s['note']}", s["move"], s["sfx"], s["cout"]]
        o.append("| "+" | ".join(r)+" |\n"); rows.append([s["id"], round(s["t"], 2), round(s["t"]+s["dur"], 2), " ".join(s["audio"]), s["note"], s["move"], s["sfx"], s["cout"]])
srt = []
def cue(t, d, x, i):
    if x["seg"][i]: srt.append((t, t+d, x["seg"][i]))
for s in SHOTS:
    t = s["t"] + s["air"]*.4
    for a in s["audio"]:
        x, ix = ref(a)
        for i in ix: d = segs(x)[i]; cue(t, d-(x["pause"] if i == len(x["seg"])-1 else GAP), x, i); t += d
for k, c in enumerate(SCENES):
    if c[2] is None: continue
    q = [x for x in L if x["sc"] == c[0]]; a, b = bounds(k); air = (b-a-sum(sum(segs(x)) for x in q))/(len(q)+1); t = a+air
    o.append(f"\n## {c[0]} (เวลาเสียง)\n\n{c[3]}\n\n| เวลา | Audio | ผู้พูด | บท |\n|---|---|---|---|\n")
    for x in q:
        o.append(f"| {tc(t)} | {x['id']}{' (ใช้ซ้ำ)' if x['reuse'] else ''} | {BASE[x['v']][0]} | {flat(' '.join(x['seg']))} |\n")
        rows.append([x["id"], round(t, 2), round(t+sum(segs(x)), 2), x["id"], flat(" ".join(x["seg"])), "", "", ""])
        for i, d in enumerate(segs(x)): cue(t, d-(x["pause"] if i == len(x["seg"])-1 else GAP), x, i); t += d
        t += air
w("09_EDIT/EP01_TIMELINE.md", "".join(o))
with open(R/"09_EDIT/EP01_TIMELINE.csv", "w", newline="", encoding="utf-8-sig") as f:
    c = csv.writer(f); c.writerow("ID START_SEC END_SEC AUDIO CONTENT MOVE SFX CUT_OUT".split()); c.writerows(rows)
w("09_EDIT/EP01_DRAFT.srt", "".join(f"{i}\n{tc(a,1)} --> {tc(b,1)}\n{t}\n\n" for i, (a, b, t) in enumerate(srt, 1)))
assert all(p[1] <= n[0]+.01 for p, n in zip(srt, srt[1:])), "ซับซ้อนกัน"

print("รวม", tc(END), "| ไฟล์เสียงใหม่", len(new), "| ภาพใหม่", DETAILED[0], "ถึง", DETAILED[-1], sum(map(isnew, SHOTS)), "| AI motion", sum(map(isai, SHOTS)))
for i, c in enumerate(SCENES): print(c[0], tc(bounds(i)[0]), round(bounds(i)[1]-bounds(i)[0], 1))
print({v: sum(x["v"] == v for x in new) for v in BASE})
