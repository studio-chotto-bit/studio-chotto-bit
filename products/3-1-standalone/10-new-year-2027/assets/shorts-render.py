#!/usr/bin/env python3
"""New Year 2027 Shorts renderer (parameterized numbers).

Usage:
  python3 shorts-render.py     # uses shorts-params.json next to this script; regenerates voice each run
  python3 shorts-render.py --params shorts-params.json --out shorts-new-year-2027-1080x1920.mp4

Numbers (articles/chars) come from params.json. While status != "final",
the number scene shows a 確定前・差し替え待ち badge so a provisional
render can never be mistaken for the final cut. After the 21:40 update,
edit params.json (articles/articles_kana/chars/chars_kana, status=final)
and rerun; voice, subtitles, BGM and mux are all regenerated here.
No secrets, no network except the local tts CLI, no external assets.
"""
import argparse, hashlib, json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--params", default=os.path.join(HERE, "shorts-params.json"))
ap.add_argument("--out", default=os.path.join(HERE, "shorts-new-year-2027-1080x1920.mp4"))
ap.add_argument("--work", default=os.path.join(HERE, "work"))
args = ap.parse_args()
P = json.load(open(args.params, encoding="utf-8"))
FINAL = P.get("status") == "final"
os.makedirs(args.work, exist_ok=True)

W, H, FPS = 1080, 1920, 24
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def font(s, bold=True): return ImageFont.truetype(FB if bold else FR, s, index=0)

# title, subtitle1, subtitle2, kind, voice (kana-forced readings)
SCENES = [
    ("あけまして、\n実験のはじまりです", "2027年、作る人数を増やします", "CHOTTO BITの新年挨拶", "sunrise",
     "あけましておめでとうございます。2027年は、作る人数を増やして実験を続けます。"),
    ("2026年を振り返ると", f"note記事 {P['articles_over']}本超", "有料記事も初めて買っていただけました", "numbers",
     f"2026年は、のーと記事が{P['articles_kana']}本超。有料記事も初めて買っていただけました。"),
    ("変わるのは、作る人数", "one検品・two素材", "studio辛口・soulala統括", "roles",
     "役割を分け、公開前に入口と数字をもう一度確かめます。"),
    ("1月の予定", "3日・5日・11日・18日・25日から", "日程は前後することがあります", "timeline",
     "1月は、エーアイ発表、アイフォーン、ジーニー、ネットフリックス、ディープシーク。日程は前後することがあります。"),
    ("実験として続けます", "失敗も書きます", "入口を強く、届く距離を短く", "experiment",
     "失敗も書きます。今年は入口を強くし、届く距離を短くします。"),
    ("今年も、ちょっとずつ", "詳しくは記事で", "リンクはプロフィールに", "closing",
     "今年も、ちょっとずつ公開します。詳しくは記事で。リンクはプロフィールにあります。"),
]

# --- voice synthesis (regenerated every run so number changes propagate) ---
VOICE_DUR = []
for i, s in enumerate(SCENES):
    vp = os.path.join(args.work, f"voice-{i+1}.mp3")
    subprocess.run(["/opt/hatch/bin/tts", "speak", "--text", s[4], "--language", "ja",
                    "--speed", "108", "--format", "mp3", "--output", vp],
                   check=True, capture_output=True, text=True)
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", vp], text=True).strip())
    VOICE_DUR.append(dur)
    print(f"voice {i+1}: {dur:.2f}s")
PAD = 0.35
STARTS, _t = [], 0.0
for d in VOICE_DUR:
    STARTS.append(_t); _t += d + PAD
DUR = _t
print("DUR", round(DUR, 2), "starts", [round(s, 2) for s in STARTS], "final" if FINAL else "PROVISIONAL")

# background: deep navy gradient
px = np.zeros((H, W, 3), dtype=np.uint8)
for y in range(H):
    k = y / H
    px[y, :, 0] = int(18 + 16 * k); px[y, :, 1] = int(22 + 14 * k); px[y, :, 2] = int(52 + 26 * (1 - k))
BG = Image.fromarray(px)

def rounded(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)
def center(d, y, text, f, fill, spacing=14):
    d.multiline_text((W // 2, y), text, font=f, fill=fill, anchor="ma", align="center", spacing=spacing)

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img, "RGBA")
    for i in range(90):  # stars
        x = (i * 167 + 53) % W; y = (i * 197 + 29) % 1280; r = 2 + (i % 3)
        a = 70 + int(60 * math.sin(t * 2.2 + i * 1.7))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 225, 160, max(25, a)))
    rounded(d, [300, 80, 780, 146], 33, (196, 132, 40, 255))
    center(d, 93, "2027 正月記事", font(36), (255, 255, 255, 255))
    idx = max(i for i, s in enumerate(STARTS) if t >= s)
    local = t - STARTS[idx]
    fade = min(1, local / 0.35); alpha = int(255 * fade)
    slide = int((1 - min(1, local / 0.4)) * 34)
    title, sub1, sub2, kind, _ = SCENES[idx]
    center(d, 190 + slide, title, font(80), (250, 246, 238, alpha), spacing=16)
    prog = min(1, max(0, (local - 0.3) / 1.6))
    rounded(d, [80, 500, 1000, 960], 40, (255, 255, 255, 26), outline=(255, 217, 122, 120), width=3)
    if kind == "sunrise":
        # rising sun + generic kadomatsu-like bamboo (no logos / official motifs)
        cx, cy = 540, 760
        for rr, col in [(175,(255,170,90,255)),(138,(255,205,110,255)),(100,(255,232,160,255))]:
            d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],fill=col)
        d.rectangle([120,800,960,920],fill=(24,30,66,255))
        for bx in (210,870):
            for j,hh in enumerate([240,300,210]):
                x=bx+(j-1)*44
                rounded(d,[x-17,880-hh,x+17,880],14,(70,160,110,255))
                d.line([x-17,880-hh+70,x+17,880-hh+70],fill=(40,110,75,255),width=5)
            for j in range(7):
                x=bx-70+j*24; y=620+((j*37)%50)
                d.ellipse([x-28,y-12,x+28,y+12],fill=(90,190,120,255))
        center(d, 885, "2027年のはじまり", font(40), (255,240,210,255))
    elif kind == "numbers":
        center(d, 540, f"{P['articles_over']}本超", font(150), (255,217,122,255))
        center(d, 730, "note記事", font(72), (250,246,238,255))
        center(d, 850, "数字は記録どおり", font(40), (220,215,240,255))
        if not FINAL:
            rounded(d, [330, 880, 750, 940], 30, (220, 80, 80, 255))
            center(d, 892, "確定前・差し替え待ち", font(34), (255, 255, 255, 255))
    elif kind == "roles":
        roles=[("one","検品"),("two","素材"),("studio","辛口"),("soulala","統括")]
        cols=[(140,220,255),(255,170,190),(170,255,190),(255,217,122)]
        for j,((lab,sub),col) in enumerate(zip(roles,cols)):
            cx=205+j*225; cy=690+int(12*math.sin(t*2.4+j*2.1))
            rounded(d,[cx-95,cy-120,cx+95,cy+120],28,col+(255,))
            d.text((cx,cy-28),lab,font=font(40),fill=(40,30,60,255),anchor="mm")
            d.text((cx,cy+38),sub,font=font(40),fill=(40,30,60,255),anchor="mm")
        center(d, 870, "公開前に入口と数字を確認", font(40), (255,240,210,255))
    elif kind == "timeline":
        items=[("1/3","AI発表"),("1/5","iPhone"),("1/11","Genie"),("1/18","Netflix"),("1/25","DeepSeek")]
        d.line([130,720,950,720],fill=(255,217,122,220),width=8)
        for j,(dt,lab) in enumerate(items):
            x=165+j*188; prog_j=min(1,max(0,prog*1.5-j*0.18))
            r=int(52*prog_j)+8
            d.ellipse([x-r,720-r,x+r,720+r],fill=(255,217,122,255))
            center(d, 590, dt, font(42), (255,240,210,255)) if False else None
            d.text((x,625),dt,font=font(40),fill=(255,240,210,255),anchor="mm")
            d.text((x,815),lab,font=font(34),fill=(250,246,238,255),anchor="mm")
        center(d, 880, "2026年12月28日時点の予定", font(38), (220,215,240,255))
    elif kind == "experiment":
        for j,lab in enumerate(["失敗も書く","入口を強くする"]):
            y=590+j*175
            rounded(d,[170,y,910,y+125],30,(255,244,214,255))
            center(d,y+34,lab,font(54),(90,58,12,255))
    elif kind == "closing":
        cx,cy=540,700
        for rr,col in [(170,(255,170,90,255)),(128,(255,205,110,255)),(88,(255,232,160,255))]:
            d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],fill=col)
        center(d, 850, "2027年もよろしくお願いします", font(44), (255,240,210,255))
    # maru: clear zone y 1040..1360 (below panel, above subtitle 1410)
    targets = [270, 450, 630, 790, 630, 540]
    if idx == 0:
        mx = targets[0]
    else:
        k = min(1, local / 0.8); k = k * k * (3 - 2 * k)
        mx = targets[idx - 1] + (targets[idx] - targets[idx - 1]) * k
    bounce = abs(math.sin(t * 3.2)) * 24
    my = 1200 - bounce; r = 100
    d.ellipse([mx - 82, 1312, mx + 82, 1344], fill=(0, 0, 0, 90))
    for rr in range(r, 0, -4):
        k = rr / r
        col = (int(255 - 35 * (1 - k)), int(183 - 38 * (1 - k)), int(158 - 30 * (1 - k)), 255)
        d.ellipse([mx - rr, my - rr, mx + rr, my + rr], fill=col)
    d.ellipse([mx - 58, my - 74, mx - 8, my - 32], fill=(255, 225, 205, 150))
    for ex in (-34, 34):
        d.ellipse([mx + ex - 9, my - 13, mx + ex + 9, my + 13], fill=(60, 40, 35, 255))
    d.arc([mx - 19, my + 8, mx + 19, my + 40], start=15, end=165, fill=(60, 40, 35, 255), width=6)
    # subtitle box
    rounded(d, [60, 1410, 1020, 1670], 36, (255, 250, 242, 244))
    center(d, 1446, sub1, font(54), (52, 36, 86, alpha))
    center(d, 1536, sub2, font(52), (150, 95, 25, alpha))
    rounded(d, [90, 1745, 990, 1765], 10, (255, 255, 255, 60))
    rounded(d, [90, 1745, 90 + max(22, 900 * min(1, t / DUR)), 1765], 10, (255, 217, 122, 255))
    if t < 0.4 or t > DUR - 0.5:
        a = int(255 * (1 - min(t / 0.4, (DUR - t) / 0.5, 1)))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, max(0, a)))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    return img

for i, s in enumerate(STARTS):
    frame(s + VOICE_DUR[i] / 2).save(os.path.join(args.work, f"scene{i+1}.png"))

# --- BGM: self-composed, bright 132bpm C-G-Am-F (same family as prior Shorts) ---
sr = 48000; n = int(sr * DUR); tt = np.arange(n) / sr
bpm = 132; beat = 60 / bpm; bar_len = beat * 4
chords = [[261.63, 329.63, 392.00], [196.00, 246.94, 293.66],
          [220.00, 261.63, 329.63], [174.61, 220.00, 261.63]]
roots = [130.81, 98.00, 110.00, 87.31]
bgm = np.zeros(n)
for bi in range(int(DUR / bar_len) + 1):
    ch = chords[bi % 4]; root = roots[bi % 4]; start = int(bi * bar_len * sr); L = int(bar_len * sr)
    for f in ch:
        seg = np.sin(2 * np.pi * f * tt[:L]) * 0.045 + np.sin(2 * np.pi * f * 2 * tt[:L]) * 0.012
        env = np.minimum(1, np.arange(L) / (0.08 * sr)) * np.minimum(1, (L - np.arange(L)) / (0.15 * sr))
        e = min(n, start + L); bgm[start:e] += seg[:e - start] * env[:e - start]
    notes = ch + [ch[0] * 2, ch[1] * 2, ch[2] * 2, ch[0] * 4]
    for s in range(16):
        st = int((bi * bar_len + s * beat / 4) * sr); ln = int(beat / 4 * sr * 1.8)
        if st >= n: break
        f = notes[s % len(notes)] * 2; seg_t = np.arange(min(ln, n - st)) / sr
        bgm[st:st + len(seg_t)] += (np.sin(2 * np.pi * f * seg_t) * 0.11 +
                                    np.sin(2 * np.pi * f * 2 * seg_t) * 0.035) * np.exp(-seg_t * 7)
    for s in range(8):
        st = int((bi * bar_len + s * beat / 2) * sr); ln = int(beat / 2 * sr)
        if st >= n: break
        seg_t = np.arange(min(ln, n - st)) / sr
        bgm[st:st + len(seg_t)] += np.sin(2 * np.pi * root * (2 if s % 4 == 3 else 1) * seg_t) * 0.16 * np.exp(-seg_t * 4)
        if s % 2 == 0:
            ln2 = int(0.14 * sr); seg2 = np.arange(min(ln2, n - st)) / sr
            bgm[st:st + len(seg2)] += np.sin(2 * np.pi * (110 - 55 * seg2 / 0.14) * seg2) * 0.28 * np.exp(-seg2 * 18)
        else:
            ln2 = int(0.05 * sr); rng = np.random.default_rng(bi * 10 + s)
            noise = np.diff(np.concatenate([[0], rng.standard_normal(min(ln2, n - st))]))
            bgm[st:st + len(noise)] += noise * 0.05 * np.exp(-np.arange(len(noise)) / (0.015 * sr))
bgm *= np.minimum(1, tt / 0.5) * np.minimum(1, (DUR - tt) / 1.2)
bgm *= 0.5 / max(0.001, np.max(np.abs(bgm)))

voice = np.zeros(n)
for i in range(len(SCENES)):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(args.work, f"voice-{i+1}.mp3"),
                          "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    st = int((STARTS[i] + 0.15) * sr); e = min(n, st + len(a))
    voice[st:e] += a[:e - st]
vrms = np.sqrt(np.mean(voice[voice != 0] ** 2)); brms = np.sqrt(np.mean(bgm ** 2))
bgm *= (vrms * 10 ** (-13 / 20)) / brms
print("voice rms db", round(20 * np.log10(vrms), 1),
      "bgm rms db", round(20 * np.log10(np.sqrt(np.mean(bgm ** 2))), 1))
mix = np.column_stack([voice + bgm, voice + bgm * 0.96])
peak = np.max(np.abs(mix))
if peak > 0.89: mix *= 0.89 / peak
mixp = os.path.join(args.work, "mix.wav")
with wave.open(mixp, "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
    wf.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())

silent = os.path.join(args.work, "silent.mp4")
proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                         "-crf", "19", "-preset", "medium", silent],
                        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for i in range(int(DUR * FPS)):
    proc.stdin.write(frame(i / FPS).tobytes())
proc.stdin.close(); proc.wait()
assert proc.returncode == 0, "silent render failed"
subprocess.run(["ffmpeg", "-y", "-i", silent, "-i", mixp,
                "-af", "loudnorm=I=-16:TP=-1.5", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
                "-shortest", args.out], check=True, capture_output=True)
data = open(args.out, "rb").read()
print("OUT", args.out, len(data), "bytes sha256", hashlib.sha256(data).hexdigest(),
      "dur", round(DUR, 2), "status", P.get("status"))
