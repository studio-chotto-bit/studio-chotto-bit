#!/usr/bin/env python3
"""Shorts用縦型シーン 1080x1920 x5。字幕は下部帯、グラフ数字とは重ねない。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_assets import (vgrad, draw_maru, draw_stone, draw_board, font, text_w,
                         SANS_B, SANS_R, NAVY_T, NAVY_B, WHITE, GOLD, TEAL, INK)
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
SUB_Y = 1540  # 字幕帯の上端。グラフ・数字はこれより上に収める

def base():
    img = vgrad(W, H, NAVY_T, NAVY_B).convert("RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([-300, -420, 900, 780], fill=(240, 184, 84, 40))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(110)))
    return img

def subtitle(img, lines):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([48, SUB_Y, W - 48, SUB_Y + 300], radius=28, fill=(8, 16, 26, 225))
    f = font(SANS_B, 52)
    y = SUB_Y + (300 - len(lines) * 78) // 2 + 6
    for ln in lines:
        d.text(((W - text_w(d, ln, f)) / 2, y), ln, font=f, fill=WHITE + (255,))
        y += 78

def center(d, s, y, f, fill):
    d.text(((W - text_w(d, s, f)) / 2, y), s, font=f, fill=fill)

def board_with_stones(img, x, y, size, stones):
    board, m, sx, sy = draw_board(size, size, cells=10)
    for gx, gy, black in stones:
        draw_stone(board, m + gx * sx, m + gy * sy, sx * 0.46, black)
    img.alpha_composite(board, (x, y))

def scene1():
    img = base(); d = ImageDraw.Draw(img)
    center(d, "結論から", 150, font(SANS_B, 64), GOLD + (255,))
    center(d, "60勝0敗", 260, font(SANS_B, 230), WHITE + (255,))
    center(d, "AlphaGo Master", 560, font(SANS_B, 72), (196, 214, 228, 255))
    board_with_stones(img, 190, 720, 700, [(2, 3, True), (4, 4, False), (6, 2, True), (7, 6, False), (3, 7, True)])
    draw_maru(img, 830, 1330, 130)
    subtitle(img, ["AlphaGo Masterは", "世界のトップ棋士に60勝0敗でした"])
    img.convert("RGB").save(os.path.join(OUT, "shorts-scene1.png"))

def scene2():
    img = base(); d = ImageDraw.Draw(img)
    center(d, "2016年の年末", 150, font(SANS_B, 64), GOLD + (255,))
    center(d, "正体不明の", 270, font(SANS_B, 110), WHITE + (255,))
    center(d, "「Master」", 420, font(SANS_B, 150), WHITE + (255,))
    board_with_stones(img, 190, 700, 700, [(2, 2, True), (3, 4, False), (5, 3, True),
                                           (6, 6, False), (4, 7, True), (8, 5, True), (7, 8, False)])
    draw_maru(img, 240, 1340, 110)
    subtitle(img, ["オンラインに現れて7日間で60連勝", "世界1位の柯潔にも3勝"])
    img.convert("RGB").save(os.path.join(OUT, "shorts-scene2.png"))

def scene3():
    img = base(); d = ImageDraw.Draw(img)
    center(d, "強さの指標 Elo", 140, font(SANS_B, 72), WHITE + (255,))
    # 縦棒2本：数字は棒の上（y<1000）、字幕帯（1540〜）と分離
    base_y, max_h = 1330, 780
    for cx, label, elo, col in [(330, "Lee版", 3739, (96, 130, 160)), (750, "Master", 4858, (238, 138, 76))]:
        bh = max_h * elo / 5500
        d.rounded_rectangle([cx - 130, base_y - bh, cx + 130, base_y], radius=20, fill=col + (255,))
        center_at = cx - text_w(d, f"{elo:,}", font(SANS_B, 84)) / 2
        d.text((center_at, base_y - bh - 120), f"{elo:,}", font=font(SANS_B, 84), fill=WHITE + (255,))
        d.text((cx - text_w(d, label, font(SANS_B, 56)) / 2, base_y + 26), label,
               font=font(SANS_B, 56), fill=(196, 214, 228, 255))
    d.line([(120, base_y), (960, base_y)], fill=(140, 160, 180, 255), width=4)
    center(d, "+1,119", 300, font(SANS_B, 96), GOLD + (255,))
    subtitle(img, ["Elo 200差で勝率およそ75%", "1,119差は、次元が違います"])
    img.convert("RGB").save(os.path.join(OUT, "shorts-scene3.png"))

def chip(d, x, y, s, col):
    d.rounded_rectangle([x, y, x + s, y + s], radius=18, fill=col + (255,))
    d.rounded_rectangle([x + s * 0.28, y + s * 0.28, x + s * 0.72, y + s * 0.72],
                        radius=10, outline=WHITE + (255,), width=6)

def scene4():
    img = base(); d = ImageDraw.Draw(img)
    center(d, "しかも計算機は", 150, font(SANS_B, 72), WHITE + (255,))
    center(d, "TPU 48 → 4", 300, font(SANS_B, 150), GOLD + (255,))
    center(d, "分散構成から、1台へ", 520, font(SANS_B, 60), (196, 214, 228, 255))
    # 大きめチップ4個だけ（密集回避）
    for i in range(4):
        chip(d, 150 + i * 210, 760, 170, TEAL if i % 2 == 0 else (238, 138, 76))
    center(d, "12分の1で、ずっと強くなった", 1080, font(SANS_B, 68), WHITE + (255,))
    draw_maru(img, 540, 1320, 105)
    subtitle(img, ["TPU 48基の分散構成から", "わずか4基・1台へ"])
    img.convert("RGB").save(os.path.join(OUT, "shorts-scene4.png"))

def scene5():
    img = base(); d = ImageDraw.Draw(img)
    board_with_stones(img, 240, 180, 600, [(2, 3, True), (5, 4, False), (7, 7, True), (4, 8, False)])
    draw_maru(img, 540, 980, 190)
    d = ImageDraw.Draw(img)
    center(d, "なぜ止まらなかったのか", 1250, font(SANS_B, 76), WHITE + (255,))
    center(d, "中身は note の記事で", 1370, font(SANS_B, 60), GOLD + (255,))
    subtitle(img, ["60勝0敗の理由を", "noteでまとめています"])
    img.convert("RGB").save(os.path.join(OUT, "shorts-scene5.png"))

if __name__ == "__main__":
    scene1(); scene2(); scene3(); scene4(); scene5()
    print("scenes done")
