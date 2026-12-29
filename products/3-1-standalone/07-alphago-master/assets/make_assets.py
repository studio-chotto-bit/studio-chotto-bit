#!/usr/bin/env python3
"""AlphaGo Master 記事素材（コード描画）。まる=ピーチ球体+点目+小口のみ、手足・耳・身体なし。"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os

OUT = os.path.dirname(os.path.abspath(__file__))
SANS_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANS_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

NAVY_T, NAVY_B = (13, 27, 42), (27, 52, 72)
INK = (24, 28, 34)
WHITE = (250, 248, 243)
GOLD = (240, 184, 84)
PEACH = (255, 183, 140)
TEAL = (64, 160, 158)
CREAM = (250, 247, 240)

def font(path, size):
    return ImageFont.truetype(path, size)

def vgrad(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img

def radial_sphere(size, base, light, dark):
    """中心から少しずれた光源の球体を返す（RGBA）。"""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = img.load()
    cx, cy, r = size / 2, size / 2, size / 2 - 1
    lx, ly = cx - r * 0.38, cy - r * 0.42
    for y in range(size):
        for x in range(size):
            dx, dy = x - cx, y - cy
            dist = math.hypot(dx, dy)
            if dist <= r:
                # 光源方向の明るさ + 縁の暗さ
                nx, ny = dx / r, dy / r
                nz = math.sqrt(max(0.0, 1 - nx * nx - ny * ny))
                lx_n, ly_n, lz_n = -0.45, -0.55, 0.70
                diff = max(0.0, nx * lx_n + ny * ly_n + nz * lz_n)
                t = 0.25 + 0.75 * diff
                col = []
                for i in range(3):
                    c = dark[i] + (base[i] - dark[i]) * min(1.0, t * 1.25)
                    c = c + (light[i] - c) * max(0.0, diff - 0.72) * 2.2
                    col.append(int(max(0, min(255, c))))
                a = 255 if dist < r - 1.5 else int(255 * (r - dist) / 1.5)
                px[x, y] = (col[0], col[1], col[2], a)
    return img

def draw_maru(canvas, cx, cy, r, shadow=True):
    """まる：ピーチ球体＋点の目＋小さな口だけ。手足・耳・身体なし。"""
    if shadow:
        sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        sd.ellipse([cx - r * 0.82, cy + r * 0.78, cx + r * 0.82, cy + r * 1.08], fill=(0, 0, 0, 90))
        canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r * 0.12)))
    sphere = radial_sphere(int(r * 2), PEACH, (255, 226, 198), (232, 130, 92))
    canvas.alpha_composite(sphere, (int(cx - r), int(cy - r)))
    d = ImageDraw.Draw(canvas)
    eye_r = max(3, r * 0.055)
    for ex in (cx - r * 0.30, cx + r * 0.30):
        d.ellipse([ex - eye_r, cy - r * 0.10 - eye_r, ex + eye_r, cy - r * 0.10 + eye_r], fill=(58, 36, 30, 255))
    # 小さな口（笑顔の弧）
    mw, mh = r * 0.30, r * 0.22
    d.arc([cx - mw / 2, cy + r * 0.10, cx + mw / 2, cy + r * 0.10 + mh],
          start=15, end=165, fill=(58, 36, 30, 255), width=max(3, int(r * 0.045)))

def draw_stone(canvas, cx, cy, r, black=True):
    if black:
        s = radial_sphere(int(r * 2), (52, 56, 64), (150, 158, 170), (12, 13, 17))
    else:
        s = radial_sphere(int(r * 2), (246, 244, 238), (255, 255, 255), (176, 172, 160))
    # 影
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([cx - r * 0.9, cy + r * 0.55, cx + r * 0.95, cy + r * 1.02], fill=(0, 0, 0, 70))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r * 0.10)))
    canvas.alpha_composite(s, (int(cx - r), int(cy - r)))

def draw_board(w, h, cells=12):
    """碁盤（木目調グラデ＋格子）。石は呼び出し側で大きめ少なめに置く。"""
    img = vgrad(w, h, (238, 199, 130), (214, 164, 92)).convert("RGBA")
    d = ImageDraw.Draw(img)
    # 木目（薄い横線）
    for i in range(0, h, 52):
        d.line([(0, i), (w, i + 6)], fill=(200, 150, 80, 22), width=6)
    m = int(min(w, h) * 0.07)
    step_x = (w - 2 * m) / cells
    step_y = (h - 2 * m) / cells
    for i in range(cells + 1):
        x = m + i * step_x
        d.line([(x, m), (x, h - m)], fill=(90, 62, 32, 220), width=3)
        y = m + i * step_y
        d.line([(m, y), (w - m, y)], fill=(90, 62, 32, 220), width=3)
    d.rectangle([2, 2, w - 3, h - 3], outline=(120, 84, 44, 255), width=6)
    return img, m, step_x, step_y

def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]

# ---------- 見出し画像 1280x670 ----------
def heading():
    SS = 2
    W, H = 1280 * SS, 670 * SS
    img = vgrad(W, H, NAVY_T, NAVY_B).convert("RGBA")
    d = ImageDraw.Draw(img)
    # 背後の大きな光（小さな丸点の密集は使わない）
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([640 * SS, -260 * SS, 1420 * SS, 520 * SS], fill=(240, 184, 84, 46))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90 * SS)))
    d = ImageDraw.Draw(img)

    # 右：碁盤（少し傾ける）
    bw, bh = 520 * SS, 520 * SS
    board, m, sx, sy = draw_board(bw, bh, cells=11)
    stones = [(2, 3, True), (3, 3, False), (4, 4, True), (7, 2, False),
              (8, 5, True), (6, 8, False), (9, 9, True), (3, 8, True)]
    for gx, gy, black in stones:
        draw_stone(board, m + gx * sx, m + gy * sy, sx * 0.46, black)
    board = board.rotate(3, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(board, (700 * SS, 62 * SS))

    # まる（盤の左下に重ねる）
    draw_maru(img, 712 * SS, 512 * SS, 92 * SS)
    d = ImageDraw.Draw(img)

    # 左：文字
    x = 72 * SS
    # キッカーピル
    kf = font(SANS_B, 27 * SS)
    kicker = "AIの転換点"
    kw = text_w(d, kicker, kf)
    d.rounded_rectangle([x, 84 * SS, x + kw + 44 * SS, 136 * SS], radius=26 * SS, outline=GOLD + (255,), width=3 * SS)
    d.text((x + 22 * SS, 94 * SS), kicker, font=kf, fill=GOLD + (255,))

    tf = font(SANS_B, 168 * SS)
    d.text((x - 6 * SS, 168 * SS), "60勝0敗", font=tf, fill=WHITE + (255,))
    # 金の下線
    d.rectangle([x, 372 * SS, x + 150 * SS, 382 * SS], fill=GOLD + (255,))

    sf = font(SANS_B, 47 * SS)
    d.text((x, 408 * SS), "AlphaGo Masterは", font=sf, fill=WHITE + (255,))
    d.text((x, 472 * SS), "なぜ止まらなかったのか", font=sf, fill=WHITE + (255,))

    nf = font(SANS_R, 27 * SS)
    d.text((x, 566 * SS), "2016.12.29 – 2017.1.4　オンライン対局", font=nf, fill=(176, 196, 212, 255))

    img = img.resize((1280, 670), Image.LANCZOS).convert("RGB")
    img.save(os.path.join(OUT, "heading-1280x670.png"))
    img.save(os.path.join(OUT, "heading-1280x670.jpg"), quality=92)

# ---------- 帯画像 1280x240 ----------
def band():
    SS = 2
    W, H = 1280 * SS, 240 * SS
    img = vgrad(W, H, NAVY_T, NAVY_B).convert("RGBA")
    # 右端に碁盤を切り取る
    board, m, sx, sy = draw_board(560 * SS, 560 * SS, cells=11)
    for gx, gy, black in [(3, 3, True), (5, 4, False), (7, 6, True), (4, 8, False), (8, 3, True)]:
        draw_stone(board, m + gx * sx, m + gy * sy, sx * 0.46, black)
    img.alpha_composite(board, (880 * SS, -170 * SS))
    # 盤との境に金ライン
    d = ImageDraw.Draw(img)
    d.rectangle([864 * SS, 0, 868 * SS, H], fill=GOLD + (255,))

    draw_maru(img, 138 * SS, 118 * SS, 78 * SS)
    d = ImageDraw.Draw(img)
    d.text((252 * SS, 52 * SS), "60勝0敗", font=font(SANS_B, 84 * SS), fill=WHITE + (255,))
    d.text((256 * SS, 158 * SS), "AlphaGo Master ― 止まらなかった7日間",
           font=font(SANS_B, 29 * SS), fill=(196, 214, 228, 255))
    img = img.resize((1280, 240), Image.LANCZOS).convert("RGB")
    img.save(os.path.join(OUT, "band-1280x240.png"))

# ---------- Elo/TPU 比較図 1280x880 ----------
def chart():
    SS = 2
    W, H = 1280 * SS, 880 * SS
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    d.text((64 * SS, 48 * SS), "強くなって、小さくなった", font=font(SANS_B, 54 * SS), fill=INK + (255,))
    d.text((66 * SS, 124 * SS), "AlphaGo各版のEloと、評価対局のハードウェア",
           font=font(SANS_R, 30 * SS), fill=(96, 100, 108, 255))
    draw_maru(img, 1170 * SS, 96 * SS, 52 * SS)
    d = ImageDraw.Draw(img)

    rows = [
        ("AlphaGo Fan", "2015", 3144, "176 GPU・分散", (150, 158, 168)),
        ("AlphaGo Lee", "2016", 3739, "48 TPU・分散", (96, 130, 160)),
        ("AlphaGo Master", "2017", 4858, "4 TPU・1台", (238, 138, 76)),
        ("AlphaGo Zero", "2017", 5185, "4 TPU・1台", TEAL),
    ]
    x0, x1 = 372 * SS, 1080 * SS
    vmax = 5500
    y = 216 * SS
    row_h = 118 * SS
    # グリッド
    for v in range(0, 5501, 1000):
        gx = x0 + (x1 - x0) * v / vmax
        d.line([(gx, y - 14 * SS), (gx, y + row_h * 4 - 34 * SS)], fill=(222, 216, 202, 255), width=2 * SS)
        s = f"{v:,}"
        d.text((gx - text_w(d, s, font(SANS_R, 22 * SS)) / 2, y + row_h * 4 - 26 * SS),
               s, font=font(SANS_R, 22 * SS), fill=(140, 142, 148, 255))
    for name, year, elo, hw, col in rows:
        hl = "Master" in name
        d.text((64 * SS, y + 2 * SS), name, font=font(SANS_B, 31 * SS),
               fill=(196, 96, 40, 255) if hl else INK + (255,))
        d.text((64 * SS, y + 46 * SS), f"{year}　{hw}", font=font(SANS_R, 25 * SS),
               fill=(196, 96, 40, 255) if hl else (110, 114, 120, 255))
        bw = (x1 - x0) * elo / vmax
        d.rounded_rectangle([x0, y, x0 + bw, y + 56 * SS], radius=12 * SS, fill=col + (255,))
        d.text((x0 + bw + 18 * SS, y + 4 * SS), f"{elo:,}", font=font(SANS_B, 40 * SS),
               fill=(196, 96, 40, 255) if hl else INK + (255,))
        y += row_h

    # コールアウト
    cy = y + 6 * SS
    d.rounded_rectangle([64 * SS, cy, 1216 * SS, cy + 74 * SS], radius=16 * SS, fill=(20, 34, 48, 255))
    msg = "Lee → Master：Elo +1,119　／　TPU 48 → 4（12分の1）で、ずっと強くなった"
    mf = font(SANS_B, 29 * SS)
    d.text(((W - text_w(d, msg, mf)) / 2, cy + 17 * SS), msg, font=mf, fill=WHITE + (255,))

    d.text((64 * SS, cy + 96 * SS),
           "出典：Silver et al., Nature 550, 354–359 (2017)。Eloは1手5秒の内部評価対局による。",
           font=font(SANS_R, 23 * SS), fill=(128, 130, 136, 255))
    d.text((64 * SS, cy + 128 * SS),
           "FanのみGPU、他はTPUのため、基数の単純比較はできない。Zeroは参考（人間データなし）。",
           font=font(SANS_R, 23 * SS), fill=(128, 130, 136, 255))

    img = img.resize((1280, 880), Image.LANCZOS).convert("RGB")
    img.save(os.path.join(OUT, "elo-tpu-chart-1280x880.png"))

if __name__ == "__main__":
    heading(); band(); chart()
    print("done")
