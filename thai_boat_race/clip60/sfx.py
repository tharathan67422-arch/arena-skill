#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""สร้างเสียงประกอบจาก events.json ให้ตรงเฟรม (ใช้ numpy อย่างเดียว ไม่ต้องเปิด Blender)
    python3 sfx.py events.json out.wav [โฟลเดอร์คลังเสียง mp3] [river|house]
เสียงกระทบสังเคราะห์ตามวัสดุ: ไม้ เหล็ก ปูน ผ้า แก้ว  ใช้ซ้ำกับการประกอบบ้าน/รถได้
คลังเสียง (ถ้ามี) ใช้เฉพาะบรรยากาศ: น้ำ ฝูงชน"""
import json
import pathlib
import subprocess
import sys

import numpy as np

SR, FPS = 48000, 24
RNG = np.random.default_rng(7)


def tt(sec):
    return np.arange(int(SR * sec)) / SR


def band(x, lo, hi):
    """กรองความถี่ด้วย FFT ขอบนุ่ม"""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1)) ** 6) / (1 + (f / hi) ** 6)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def modes(freqs, decays, amps, sec):
    t = tt(sec)
    out = np.zeros_like(t)
    for f, d, a in zip(freqs, decays, amps):
        if f < SR * .45:
            out += a * np.sin(2 * np.pi * f * t + RNG.uniform(0, 1)) * np.exp(-t / d)
    return out


def click(sec, lo, hi, d):
    t = tt(sec)
    return band(RNG.normal(size=len(t)), lo, hi) * np.exp(-t / d)


def norm(x, peak=1.0):
    return x / (np.abs(x).max() + 1e-9) * peak


def wood(w):
    """ไม้: ก้องสั้น ทุ้มขึ้นเมื่อชิ้นใหญ่"""
    f = 520 * (1.35 - .95 * w) * RNG.uniform(.93, 1.07)
    b = modes(f * np.array([1, 2.57, 4.1, 6.3]), np.array([.075, .040, .024, .014]) * (.6 + w), [1, .55, .32, .2], .45)
    out = b + .8 * norm(click(.45, 700, 5200, .006))
    if w > .8:
        t = tt(.45)
        out += 1.1 * np.sin(2 * np.pi * (62 * t + 5 * np.exp(-t / .03) * -.3)) * np.exp(-t / .10)
    return norm(out)


def peg(w):
    f = 980 * RNG.uniform(.9, 1.12)
    return norm(modes(f * np.array([1, 2.4, 3.9]), [.030, .017, .010], [1, .5, .3], .2) + .5 * norm(click(.2, 1500, 7000, .003)))


def metal(w):
    """เหล็ก: กังวานยาว ฮาร์มอนิกไม่ลงตัว"""
    f = 1150 * (1.5 - .9 * w) * RNG.uniform(.96, 1.05)
    r = np.array([1, 1.51, 2.32, 2.76, 4.07, 5.4])
    return norm(modes(f * r, np.array([.34, .26, .20, .15, .10, .06]) * (.45 + w), [1, .7, .6, .45, .35, .25], 1.1) + .6 * norm(click(1.1, 2500, 12000, .004)))


def nail(w):
    f = 2700 * RNG.uniform(.92, 1.1)
    tick = modes(f * np.array([1, 1.62, 2.35]), [.045, .030, .018], [1, .6, .4], .25)
    return norm(tick * .75 + .8 * norm(click(.25, 900, 6000, .004)))


def concrete(w):
    """ปูน: ตุ้บทึบ + เศษกรวด"""
    t = tt(.6)
    thud = np.sin(2 * np.pi * 78 * t) * np.exp(-t / .07) + .8 * norm(band(RNG.normal(size=len(t)), 90, 900)) * np.exp(-t / .05)
    grit = band(RNG.normal(size=len(t)), 1800, 7000) * (RNG.random(len(t)) > .985) * np.exp(-t / .16)
    return norm(thud + .55 * norm(grit))


def cloth(w):
    t = tt(.35)
    return norm(band(RNG.normal(size=len(t)), 500, 5200) * np.sin(np.pi * np.minimum(t / .16, 1)) ** 2 * np.exp(-t / .12))


def glass(w):
    return norm(modes(2100 * np.array([1, 1.7, 2.9, 4.3]), [.30, .2, .12, .07], [1, .6, .5, .3], .8))


def ratchet(w):
    out = np.zeros(int(SR * .26))
    for i in range(6):
        c, p = norm(click(.03, 2200, 9000, .003)), int(i * .036 * SR)
        out[p:p + len(c)] += c * (.6 + .08 * i)
    return norm(out)


def saw(w):
    out = np.zeros(int(SR * .5))
    t = tt(.5)
    n = band(RNG.normal(size=len(t)), 900, 6500)
    teeth = .55 + .45 * np.sign(np.sin(2 * np.pi * 170 * t))
    return norm(n * teeth * np.abs(np.sin(2 * np.pi * 4 * t)) ** .6)


def bend(w):
    """ไม้ดัด: เอี๊ยดสั้น"""
    t = tt(.32)
    ph = 2 * np.pi * np.cumsum(170 + 260 * t / .32 + 25 * np.sin(60 * t)) / SR
    return norm(band(np.sign(np.sin(ph)) * (RNG.random(len(t)) * .5 + .5), 300, 2600) * np.sin(np.pi * t / .32))


def spray(w):
    t = tt(2.1)
    return norm(band(RNG.normal(size=len(t)), 2600, 9500) * np.minimum(1, t / .08) * np.minimum(1, (2.1 - t) / .25) * (.85 + .15 * np.sin(2 * np.pi * 9 * t)))


def bell(w):
    return norm(modes(1318 * np.array([1, 2.0, 2.99, 4.2]), [.9, .6, .35, .2], [1, .5, .35, .2], 2.0))


def drum(w):
    t = tt(.5)
    ph = 2 * np.pi * np.cumsum(82 + 90 * np.exp(-t / .022)) / SR
    return norm(np.sin(ph) * np.exp(-t / .13) + .35 * norm(click(.5, 300, 2600, .010)))


def water(sec, lo, hi, att, dec):
    t = tt(sec)
    n = band(RNG.normal(size=len(t)), lo, hi) * np.minimum(1, t / att) * np.exp(-t / dec)
    drops = np.zeros(len(t))
    for _ in range(int(sec * 34)):
        p, f = RNG.uniform(.03, sec * .8), RNG.uniform(700, 2400)
        k = tt(.035)
        i = int(p * SR)
        s = np.sin(2 * np.pi * (f * k + f * 6 * k * k)) * np.exp(-k / .009)
        s = s[:len(t) - i]
        drops[i:i + len(s)] += s * np.exp(-p / dec)
    return norm(norm(n) + .35 * norm(drops))


def stroke(w):
    return water(.45, 350, 3800, .02, .12)


def bigsplash(w):
    b = water(2.4, 120, 5200, .03, .55)
    t = tt(2.4)
    return norm(b + .8 * np.sin(2 * np.pi * 48 * t) * np.exp(-t / .16))


def slide(w):
    t = tt(1.5)
    x = band(RNG.normal(size=len(t)), 110, 1400) * (t / 1.5) ** .7 * np.minimum(1, (1.5 - t) / .1)
    out = norm(x) * .8
    for i in range(7):
        k, p = wood(.9), int((.12 + 1.25 * (i / 7) ** .75) * SR)
        k = k[:len(out) - p]
        out[p:p + len(k)] += .35 * k
    return norm(out)


def whistle(w):
    t = tt(.75)
    f = 2350 + 90 * np.sign(np.sin(2 * np.pi * 32 * t))
    return norm((np.sin(2 * np.pi * np.cumsum(f) / SR) + .12 * RNG.normal(size=len(t))) * np.minimum(1, t / .02) * np.minimum(1, (.75 - t) / .06))


def finish(w):
    """แตรเข้าเส้น + ฉาบ"""
    t = tt(2.2)
    x = sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (392, 494, 587)) * np.minimum(1, t / .02) * np.exp(-t / .8)
    return norm(norm(band(x, 200, 3000)) + .7 * norm(band(RNG.normal(size=len(t)), 3500, 14000)) * np.exp(-t / .5))


def seat(w):
    return norm(wood(.55)[:int(SR * .3)] + .35 * norm(cloth(1))[:int(SR * .3)])


def brick(w):
    """อิฐวางบนปูน: ก๊อกแห้ง สั้น"""
    f = 760 * RNG.uniform(.85, 1.15)
    b = modes(f * np.array([1, 1.83, 2.9, 4.4]), [.022, .016, .010, .007], [1, .7, .5, .3], .22)
    return norm(b + .9 * norm(click(.22, 500, 4200, .008)) + .25 * norm(click(.22, 2500, 8000, .03)))


def tile(w):
    """กระเบื้องดินเผา: แก๊งสั้น สูงกว่าอิฐ"""
    f = 1650 * RNG.uniform(.9, 1.12)
    return norm(modes(f * np.array([1, 1.7, 2.6, 3.8]), [.055, .040, .024, .014], [1, .6, .45, .3], .3) + .6 * norm(click(.3, 1200, 7500, .004)))


def plaster(w):
    """ปูนฉาบ: แปะ แล้วปาดเกรียง"""
    t = tt(.42)
    slap = norm(click(.42, 140, 1500, .022))
    sweep = norm(band(RNG.normal(size=len(t)), 1400, 6000)) * np.sin(np.pi * np.clip((t - .06) / .34, 0, 1)) ** 2
    return norm(slap + .38 * sweep)


def step(w):
    return norm(modes([150 * RNG.uniform(.9, 1.1), 330], [.045, .02], [1, .4], .2) + .4 * norm(click(.2, 400, 2600, .012)))


def dish(w):
    f = 2500 * RNG.uniform(.9, 1.2)
    return norm(modes(f * np.array([1, 1.58, 2.7]), [.16, .10, .05], [1, .5, .3], .5))


def door(w):
    out = np.zeros(int(SR * .7))
    a, b = norm(bend(1)) * .4, wood(.9)
    out[:len(a)] += a
    i = int(.28 * SR)
    b = b[:len(out) - i]
    out[i:i + len(b)] += b
    return norm(out)


def switch(w):
    out = np.zeros(int(SR * .2))
    for i, g in ((0, 1), (int(.035 * SR), .6)):
        c = norm(click(.05, 1500, 7000, .003))
        out[i:i + len(c)] += c * g
    return norm(out)


GAIN = dict(brick=.50, tile=.36, plaster=.50, step=.38, dish=.20, door=.50, switch=.55, wood=.62, peg=.42, metal=.42, nail=.40, screw=.30, concrete=.7, cloth=.45, glass=.4, ratchet=.28,
            saw=.42, bend=.22, spray=.20, bell=.30, drum=.62, stroke=.40, bigsplash=.95, slide=.55,
            whistle=.34, finish=.50, seat=.50)
SYNTH = dict(brick=brick, tile=tile, plaster=plaster, step=step, dish=dish, door=door, switch=switch,
             wood=wood, peg=peg, metal=metal, nail=nail, screw=ratchet, concrete=concrete, cloth=cloth, glass=glass,
             ratchet=ratchet, saw=saw, bend=bend, spray=spray, bell=bell, drum=drum, stroke=stroke, bigsplash=bigsplash,
             slide=slide, whistle=whistle, finish=finish, seat=seat)


def load(lib, name, sec):
    """อ่าน mp3 แล้ววนให้ยาวพอ คืน None ถ้าไม่มีไฟล์"""
    p = pathlib.Path(lib or "/nonexistent") / (name + ".mp3")
    if not p.exists():
        return None
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * .1
    return np.tile(x, int(np.ceil(sec * SR / len(x))))[:int(sec * SR)]


def birds(sec):
    """นกร้องห่างๆ"""
    out, p = np.zeros(int(sec * SR)), .4
    while p < sec - 1:
        base = RNG.uniform(2400, 4300)
        for j in range(RNG.integers(2, 6)):
            k = tt(RNG.uniform(.05, .11))
            f = base * (1 + RNG.uniform(-.2, .25) * k / k[-1] + .04 * np.sin(2 * np.pi * 38 * k))
            c = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * k / k[-1]) ** 2 * .1
            i = int((p + j * .13) * SR)
            c = c[:max(len(out) - i, 0)]
            out[i:i + len(c)] += c
        p += RNG.uniform(.7, 2.2)
    return out


def crickets(sec):
    """จิ้งหรีด 3 ตัว จังหวะไม่ตรงกัน"""
    t, out = tt(sec), 0
    for f, rate, a in ((4300, 1.7, .05), (4750, 2.1, .035), (3900, 1.3, .03)):
        ph = (t * rate + RNG.random()) % 1
        out = out + a * np.sin(2 * np.pi * f * t) * (ph < .42) * np.abs(np.sin(2 * np.pi * 16 * t))
    return out


def fade(n, points):
    """ซองเสียงจาก [(วินาที, ระดับ)]"""
    return np.interp(np.arange(n) / SR, *zip(*points))


def build(events, total, lib=None, place="river"):
    missing = sorted({e[1] for e in events} - set(SYNTH))
    if missing:
        raise SystemExit("ไม่มีเสียงสำหรับวัสดุ: " + ", ".join(missing))
    n = int(total * SR)
    L, R = np.zeros(n), np.zeros(n)
    for f, kind, w in events:
        if kind not in SYNTH or w <= 0:
            continue
        x = SYNTH[kind](w) * GAIN[kind] * (.35 + .65 * w) * RNG.uniform(.9, 1.05)
        i = int((f - 1) / FPS * SR)
        x = x[:max(n - i, 0)]
        pan = RNG.uniform(-.35, .35) if w < .8 else 0
        L[i:i + len(x)] += x * (1 - max(pan, 0))
        R[i:i + len(x)] += x * (1 + min(pan, 0))
    # ห้องก้องสั้นๆ ให้เสียงอยู่ในที่เดียวกัน
    ir = RNG.normal(size=(2, int(SR * .5))) * np.exp(-tt(.5) / .11)
    size = 1 << int(np.ceil(np.log2(n + ir.shape[1])))
    wet = [np.fft.irfft(np.fft.rfft(c, size) * np.fft.rfft(h, size), size)[:n] for c, h in zip((L, R), ir)]
    L, R = L + .010 * wet[0], R + .010 * wet[1]
    # บรรยากาศ
    T = total
    if place == "house":        # นกตอนกลางวัน จิ้งหรีดตอนค่ำ
        for make, pts in ((birds, [(0, .35), (36, .35), (38, .6), (45, .5), (48.5, 0), (T, 0)]),
                          (crickets, [(0, 0), (46, 0), (50, .55), (T - 1.2, .55), (T, 0)])):
            x, e = make(T), fade(n, pts)
            L, R = L + x * e, R + np.roll(x, SR // 2) * e
        mix = np.stack([L, R], 1)
        mix = np.tanh(mix * 1.15) / np.tanh(1.15)
        return mix / np.abs(mix).max() * .89
    river = load(lib, "seawaves", T)
    if river is None:
        river = norm(band(RNG.normal(size=n), 150, 1500)) * .3
    river = band(river, 120, 5000)
    env = fade(n, [(0, .10), (32.5, .12), (34, .45), (40, .35), (T - 1.5, .40), (T, 0)])
    L, R = L + river * env, R + np.roll(river, SR // 2) * env
    crowd = load(lib, "crowd", T)
    if crowd is not None:
        e = fade(n, [(0, 0), (38.5, 0), (40, .35), (47, .55), (51.5, .9), (54, 1.5), (56, 1.6), (T - 1.5, .9), (T, 0)])
        L, R = L + crowd * e, R + np.roll(crowd, SR) * e
    mix = np.stack([L, R], 1)
    mix = np.tanh(mix * 1.15) / np.tanh(1.15)
    return mix / np.abs(mix).max() * .89


if __name__ == "__main__":
    ev = json.load(open(sys.argv[1], encoding="utf-8"))
    out = build(ev, 60.0, sys.argv[3] if len(sys.argv) > 3 else None, sys.argv[4] if len(sys.argv) > 4 else "river")
    raw = (out * 32767).astype("<i2").tobytes()
    import wave
    with wave.open(sys.argv[2], "wb") as fh:
        fh.setnchannels(2), fh.setsampwidth(2), fh.setframerate(SR), fh.writeframes(raw)
    print("เขียนเสียงแล้ว", sys.argv[2], len(ev), "events")
