#!/usr/bin/env python3
"""Year-end summary Shorts renderer (parameterized numbers).

Usage:
  python3 render.py            # uses params.json next to this script; regenerates voice each run
  python3 render.py --params params.json --out shorts-year-end-summary-1080x1920.mp4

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
ap.add_argument("--params", default=os.path.join(HERE, "params.json"))
ap.add_argument("--out", default=os.path.join(HERE, "shorts-year-end-summary-1080x1920.mp4"))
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
    ("今年の全部、\n並べました", "年末まとめ、公開します", "2026年のCHOTTO BIT", "shelf",
     "今年の、ちょっとビット、全部並べました。年末まとめを公開します。"),
    ("数字で振り返る", f"記事 {P['articles']}本", f"合計 {P['chars']:,}字", "numbers",
     f"記事は{P['articles_kana']}本、合計{P['chars_kana']}字。数字で振り返る一年です。"),
    ("記事も、ゲームも", "数字を確かめる記事に", "ゲームとクイズも", "cards",
     "数字を確かめる記事に、ゲームとクイズ。作る側と読む側、両方から見た一年でした。"),
    ("約束は、そのまま", "出所を書く", "分からないは、分からないと書く", "promise",
     "出所が自己申告なら、自己申告と書く。分からないことは、分からないと書く。それが約束です。"),
    ("明日は大晦日", "来年の予告編も", "用意しています", "tomorrow",
     "明日は大晦日。来年の予告編も、用意しています。"),
    ("よいお年を", "詳しくは記事で", "リンクはプロフィールに", "closing",
     "詳しくは記事で。のーとへのリンクは、プロフィールにあります。"),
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
    center(d, 93, "2026 年末まとめ", font(36), (255, 255, 255, 255))
    idx = max(i for i, s in enumerate(STARTS) if t >= s)
    local = t - STARTS[idx]
    fade = min(1, local / 0.35); alpha = int(255 * fade)
    slide = int((1 - min(1, local / 0.4)) * 34)
    title, sub1, sub2, kind, _ = SCENES[idx]
    center(d, 190 + slide, title, font(80), (250, 246, 238, alpha), spacing=16)
    prog = min(1, max(0, (local - 0.3) / 1.6))
    rounded(d, [80, 500, 1000, 960], 40, (255, 255, 255, 26), outline=(255, 217, 122, 120), width=3)
    if kind == "shelf":
        cols = [(255, 170, 120), (140, 220, 255), (170, 255, 190), (255, 150, 190),
                (200, 180, 255), (255, 217, 122), (140, 240, 220), (255, 190, 150)]
        for j in range(8):
            x = 170 + j * 92; h = int((250 + (j % 3) * 40) * min(1, prog * 1.4 - j * 0.05) if prog > j * 0.04 else 0)
            if h > 10:
                rounded(d, [x, 880 - h, x + 68, 880], 10, cols[j] + (255,))
        d.line([140, 884, 940, 884], fill=(255, 255, 255, 200), width=8)
        center(d, 900, "今年書いたものを、棚に", font(38), (255, 240, 210, 255))
    elif kind == "numbers":
        center(d, 545, f"{P['articles']}本", font(150), (255, 217, 122, 255))
        center(d, 745, f"{P['chars']:,}字", font(96), (250, 246, 238, 255))
        if not FINAL:
            rounded(d, [330, 880, 750, 940], 30, (220, 80, 80, 255))
            center(d, 892, "確定前・差し替え待ち", font(34), (255, 255, 255, 255))
    elif kind == "cards":
        for j, (lab, col) in enumerate([("記事", (140, 220, 255)), ("ゲーム", (255, 170, 190)), ("クイズ", (170, 255, 190))]):
            cx = 280 + j * 260; cy = 700 + int(14 * math.sin(t * 2.4 + j * 2.1))
            rounded(d, [cx - 105, cy - 130, cx + 105, cy + 130], 28, col + (255,))
            d.text((cx, cy), lab, font=font(44), fill=(40, 30, 60, 255), anchor="mm")
        center(d, 880, "作る側と、読む側と", font(40), (255, 240, 210, 255))
    elif kind == "promise":
        for j, lab in enumerate(["出所を書く", "分からないと書く"]):
            y = 600 + j * 170
            rounded(d, [170, y, 910, y + 120], 30, (255, 244, 214, 255))
            center(d, y + 32, lab, font(52), (90, 58, 12, 255))
    elif kind == "tomorrow":
        center(d, 560, "12月31日", font(110), (255, 217, 122, 255))
        center(d, 730, "来年の予告編", font(64), (250, 246, 238, 255))
        center(d, 850, "大晦日特別記事", font(40), (220, 215, 240, 255))
    elif kind == "closing":
        center(d, 580, "2026年、", font(84), (250, 246, 238, 255))
        center(d, 700, "ありがとうございました", font(64), (255, 217, 122, 255))
        center(d, 860, "2027年も、ちょっとずつ", font(42), (220, 215, 240, 255))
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
