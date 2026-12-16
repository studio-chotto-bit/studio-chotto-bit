# -*- coding: utf-8 -*-
"""AI発表タイムライン図の生成スクリプト（試作版）

使い方: python3 ai-timeline-charts.py
データは DATA と EDITION を差し替える。
DATA の各行: (日付 "YYYY-MM-DD", 企業キー, 種別, 短いラベル)
種別: "model"（モデル発表）/ "price"（価格・提供条件）/ "biz"（提携・組織・プロダクト）

デザイン仕様（年末まとめ図と共通、変更しないこと）:
- ダーク背景 #171E2B ＋パネル #212C40、タイトル帯 #0D1320＋オレンジライン
- 文字は生成り白 #F7F1E3、右下に「CHOTTO BIT」、右下に正本まる（ピーチ・通常）
- 小さな丸・点の密集表現は使わない（集合体恐怖症配慮）
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
from PIL import Image, ImageDraw, ImageFilter
from datetime import date

FONT = "Noto Sans CJK JP"
found = [f.name for f in font_manager.fontManager.ttflist if FONT in f.name]
print("font found:", bool(found))
plt.rcParams["font.family"] = FONT
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = "/home/hatch/workspace/goals/paid-note-article-preparation/files/ai-timeline-prototype"
DPI = 150

BG = "#171E2B"
PANEL = "#212C40"
BAND = "#0D1320"
ACCENT = "#E8862E"
TEXT = "#F7F1E3"
SUB = "#A9B6C6"
GRID = "#41536F"

CAT_STYLE = {
    "model": dict(marker="o", color="#F6A85C", edge="#FFD9A8", label="モデル発表"),
    "price": dict(marker="D", color="#6FC3F2", edge="#BEE6FC", label="価格・提供条件"),
    "biz": dict(marker="s", color="#8FD8B6", edge="#C9F2DE", label="提携・組織・プロダクト"),
}

COMPANIES = [
    ("openai", "OpenAI"),
    ("google", "Google"),
    ("anthropic", "Anthropic"),
    ("microsoft", "Microsoft"),
    ("meta", "Meta"),
    ("xai", "xAI"),
    ("nvidia", "NVIDIA"),
    ("apple", "Apple"),
    ("deepseek", "DeepSeek"),
    ("sakana", "Sakana AI"),
]

START = date(2026, 9, 1)
END = date(2026, 12, 17)
EDITION = "2026-12-17"

DATA = [
    ("2026-09-03", "openai", "model", "GPT-6 Astra"),
    ("2026-10-26", "openai", "model", "GPT-6.1 Terra"),
    ("2026-11-17", "openai", "model", "GPT-6.2 Astra/Sol"),
    ("2026-12-02", "openai", "biz", "SpaceXと合意", 0.30, 4.5),
    ("2026-12-14", "openai", "biz", "Skydive", 0.30, -11.0),
    ("2026-10-13", "google", "model", "Argon"),
    ("2026-11-10", "google", "model", "Carbon", -0.58),
    ("2026-11-12", "google", "model", "Hydrogen"),
    ("2026-11-18", "google", "model", "Neon", 0.68),
    ("2026-12-01", "google", "price", "価格標準化", 0.68),
    ("2026-12-02", "google", "model", "Gemini 4 Live", -0.68, 2.5),
    ("2026-12-03", "google", "biz", "Pillowfort"),
    ("2026-12-09", "google", "biz", "minis", 0.30, 6.0),
    ("2026-12-14", "google", "biz", "Gemini agent", -0.32, -8.0),
    ("2026-09-01", "anthropic", "model", "Fable/Mythos 5.1"),
    ("2026-11-09", "anthropic", "model", "Fable 5.2", -0.27),
    ("2026-11-19", "anthropic", "biz", "Nasdaq 上場", 0.30, 1.2),
    ("2026-11-17", "microsoft", "model", "MAI 7モデル", "down"),
    ("2026-11-17", "microsoft", "biz", "Maia 200", 0.45, 3.5),
    ("2026-09-08", "meta", "biz", "Muse ローンチ"),
    ("2026-10-12", "meta", "model", "Muse Wonder"),
    ("2026-11-09", "meta", "model", "Ember"),
    ("2026-11-24", "meta", "biz", "Muse が IG DM に"),
    ("2026-12-10", "meta", "model", "Brain Perception\nDecoder", 0.30),
    ("2026-12-13", "meta", "biz", "Muse Voice\n日本展開", -0.32, -6.0),
    ("2026-12-15", "meta", "biz", "Muse Windows\nアプリ", 0.62, -13.0),
    ("2026-09-21", "xai", "model", "Grok 4.7"),
    ("2026-10-14", "xai", "model", "Grok Voice 3.0"),
    ("2026-09-03", "nvidia", "biz", "Hugging Face 買収合意"),
    ("2026-11-12", "nvidia", "biz", "Huang CEO 辞任"),
    ("2026-11-17", "nvidia", "biz", "Q3決算・Vera Rubin"),
    ("2026-09-14", "apple", "biz", "Siri AI ベータ"),
    ("2026-10-26", "apple", "biz", "Siri AI 日本語対応"),
    ("2026-09-10", "deepseek", "model", "V4.1 Flash"),
    ("2026-10-17", "deepseek", "model", "V4.1-1017", -0.27),
    ("2026-10-26", "sakana", "biz", "Sawara", 0.15),
    ("2026-10-28", "sakana", "biz", "API Platform"),
    ("2026-12-02", "sakana", "biz", "公式アプリ", 0.62),
    ("2026-12-15", "sakana", "biz", "Sakana Code", 0.30, -12.0),
]


def day(dstr):
    y, m, d = map(int, dstr.split("-"))
    return (date(y, m, d) - START).days


def base_fig(w, h, title):
    fig = plt.figure(figsize=(w, h), dpi=DPI)
    fig.patch.set_facecolor(BG)
    band_h = 0.075
    fig.patches.append(Rectangle((0, 1 - band_h), 1, band_h,
                                 transform=fig.transFigure, figure=fig,
                                 facecolor=BAND, edgecolor="none", zorder=1))
    fig.patches.append(Rectangle((0, 1 - band_h - 0.006), 1, 0.006,
                                 transform=fig.transFigure, figure=fig,
                                 facecolor=ACCENT, edgecolor="none", zorder=1))
    fig.text(0.035, 1 - band_h / 2, title, color=TEXT, fontsize=23,
             fontweight="bold", va="center", ha="left", zorder=2)
    fig.text(0.965, 0.018, "CHOTTO BIT", color=SUB, fontsize=12.5,
             va="bottom", ha="right", zorder=2)
    return fig


MARU_SRC = "/home/hatch/workspace/goals/paid-note-article-preparation/maru-spec/maru-normal.png"


def add_maru(png_path, height_frac=0.055, right_frac=0.878, bottom_frac=0.012):
    base = Image.open(png_path).convert("RGBA")
    W, H = base.size
    maru = Image.open(MARU_SRC).convert("RGBA")
    th = int(H * height_frac)
    maru = maru.resize((th, th), Image.LANCZOS)
    x1 = int(W * right_frac)
    y1 = int(H * (1 - bottom_frac))
    x0, y0 = x1 - th, y1 - th
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(shadow)
    sw, sh = th * 0.72, th * 0.11
    cx, cy = (x0 + x1) / 2, y1 - sh * 0.25
    d.ellipse([cx - sw / 2, cy - sh / 2, cx + sw / 2, cy + sh / 2],
              fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(max(2, int(th * 0.03))))
    out = Image.alpha_composite(base, shadow)
    out.alpha_composite(maru, (x0, y0))
    out.convert("RGB").save(png_path)
    print("maru added:", png_path)


def main():
    total_days = (END - START).days
    n = len(COMPANIES)
    fig = base_fig(16, 10.5, "AI業界 発表タイムライン（" + EDITION + "版）")
    ax = fig.add_axes([0.115, 0.10, 0.80, 0.775])
    ax.set_facecolor(PANEL)
    ypos = {key: n - 1 - i for i, (key, _) in enumerate(COMPANIES)}

    for key, _name in COMPANIES:
        ax.axhline(ypos[key], color=GRID, linewidth=0.7, linestyle=":", zorder=0)

    for md in [date(2026, 10, 1), date(2026, 11, 1), date(2026, 12, 1)]:
        ax.axvline((md - START).days, color=GRID, linewidth=1.0, zorder=0)

    label_slot = {}
    for item in DATA:
        dstr, key, cat, label = item[0], item[1], item[2], item[3]
        x = day(dstr)
        y = ypos[key]
        st = CAT_STYLE[cat]
        ax.scatter([x], [y], s=210, marker=st["marker"],
                   facecolor=st["color"], edgecolor=st["edge"],
                   linewidth=1.2, zorder=4)
        slot = label_slot.get(key, 0)
        label_slot[key] = slot + 1
        if len(item) > 4:
            if isinstance(item[4], (int, float)):
                dy = item[4]
            else:
                dy = 0.30 if item[4] == "up" else -0.38
        else:
            dy = 0.30 if slot % 2 == 0 else -0.38
        va = "bottom" if dy > 0 else "top"
        xoff = item[5] if len(item) > 5 else 0
        mm, dd = int(dstr[5:7]), int(dstr[8:10])
        ax.annotate(str(mm) + "/" + str(dd) + " " + label, (x, y),
                    xytext=(x + 1.2 + xoff, y + dy),
                    fontsize=13, color=TEXT, va=va, ha="left", zorder=5)

    ax.set_yticks([ypos[k] for k, _ in COMPANIES])
    ax.set_yticklabels([name for _, name in COMPANIES], fontsize=16, color=TEXT)
    ax.set_xlim(-2, total_days + 16)
    ax.set_ylim(-0.75, n - 0.25)
    ax.set_xticks([0, 30, 61, 91, 107])
    ax.set_xticklabels(["9/1", "10/1", "11/1", "12/1", "12/17"], fontsize=14, color=SUB)
    ax.tick_params(length=0)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    handles = [Line2D([0], [0], marker=st["marker"], color="none",
                      markerfacecolor=st["color"], markeredgecolor=st["edge"],
                      markersize=11, label=st["label"])
               for st in CAT_STYLE.values()]
    leg = ax.legend(handles=handles, loc="upper left",
                    bbox_to_anchor=(0.0, -0.055), ncol=3, frameon=False,
                    fontsize=13.5)
    for t in leg.get_texts():
        t.set_color(TEXT)

    out = OUT_DIR + "/ai-timeline-" + EDITION + ".png"
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    add_maru(out)
    print("saved:", out)


if __name__ == "__main__":
    main()


def make_header():
    """2-1-news 共通ヘッダー画像（版をまたいで使い回す、版日付・内部コードは入れない）
    少し華やかに：タイムラインのモチーフ（大きなマーカー少数＋月の目盛り）を帯状に敷く。
    小さな丸・点の密集は使わない。"""
    import numpy as np
    fig = plt.figure(figsize=(16, 8.375), dpi=120)
    fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 8.375)
    ax.axis("off")
    # 背景：パネル色に斜めの柔らかいグラデーション
    grad = np.linspace(0, 1, 256).reshape(1, -1)
    ax.imshow(grad, extent=[0, 16, 0, 8.375], aspect="auto", zorder=0,
              cmap=matplotlib.colors.LinearSegmentedColormap.from_list(
                  "bg", ["#1B2740", "#232F49"]), alpha=0.9)
    ax.add_patch(Rectangle((0, 8.375 - 0.28), 16, 0.28, facecolor=ACCENT, edgecolor="none", zorder=3))
    # タイムラインの帯（下部）：線＋大きなマーカー＋月の目盛り
    y = 1.55
    ax.plot([1.1, 14.9], [y, y], color=GRID, linewidth=2.2, zorder=2,
            solid_capstyle="round")
    marks = [(2.2, "model"), (4.6, "biz"), (7.0, "model"), (9.6, "price"),
             (12.0, "model"), (14.2, "biz")]
    for x, cat in marks:
        st = CAT_STYLE[cat]
        ax.scatter([x], [y], s=340, marker=st["marker"], facecolor=st["color"],
                   edgecolor=st["edge"], linewidth=1.6, zorder=4)
    # テキスト
    ax.text(1.1, 6.35, "AI発表タイムライン", color=TEXT, fontsize=66,
            fontweight="bold", va="center", ha="left", zorder=5)
    ax.text(1.13, 5.05, "AI業界の発表を、企業別・時系列で一望する", color="#C7D2E0",
            fontsize=27, va="center", ha="left", zorder=5)
    ax.text(1.13, 3.55, "CHOTTO BIT", color=TEXT, fontsize=23,
            va="center", ha="left", zorder=5)
    out = OUT_DIR + "/ai-news-header.png"
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    add_maru(out, height_frac=0.16, right_frac=0.93, bottom_frac=0.30)
    print("header saved:", out)
