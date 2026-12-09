"""App Store の商品ページ用の素材(ヘッダー と 検索結果)。
仕様: https://developer.apple.com/app-store/asset-best-practices/ と、その先の creative-assets-specifications
  - ヘッダー     21:9 / 3840x1646 / PNG のみ。セーフエリア 1646x661(x=1097, y=493)
  - 検索結果     3:2  / 1920x1280〜3840x2560 / PNG・JPEG。セーフエリア 最大 2168x1030(x=836, y=765)
  重要な要素はセーフエリアの中に置く。外側は、切られても困らない飾りだけ。
  アルファチャンネルなし。価格・URL・他社の名前・受賞の表示は入れない。
画面は、架空の番組(SampleData)で撮った実画面(sample/)。実在の番組は使わない(ガイドライン 5.2)。
実行: python3 design/appstore/make_creative.py(Pillow が要る)"""
import glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/appstore-screenshots/sample"
OUT = ROOT / "docs/appstore-screenshots/creative"
LOGO = ROOT / "design/brand/png/wordmark-on-dark@2x.png"
BG = (23, 28, 51)          # logo-bg #171C33
FG = (217, 220, 234)       # logo-fg #D9DCEA
BOLD = glob.glob("/System/Library/Fonts/ヒラギノ角ゴシック W7.ttc")[0]


def rounded_mask(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m


def phone(name, phone_w):
    bezel = round(phone_w * 26 / 1200)
    screen_w = phone_w - 2 * bezel
    shot = Image.open(SRC / name).convert("RGB")
    sh = round(shot.height * screen_w / shot.width)
    shot = shot.resize((screen_w, sh), Image.LANCZOS)
    ph = sh + 2 * bezel
    k = phone_w / 1200
    s = 2  # 枠はなめらかにするため、大きく描いて縮める
    frame = Image.new("RGBA", (phone_w * s, ph * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((0, 0, phone_w * s - 1, ph * s - 1), 190 * k * s, fill=(176, 180, 190))
    e = 9 * k * s
    d.rounded_rectangle((e, e, phone_w * s - e - 1, ph * s - e - 1), 181 * k * s, fill=(14, 15, 19))
    frame = frame.resize((phone_w, ph), Image.LANCZOS)
    frame.paste(shot, (bezel, bezel), rounded_mask(shot.size, round(160 * k)))
    return frame


def logo(height):
    im = Image.open(LOGO).convert("RGBA")
    return im.resize((round(im.width * height / im.height), height), Image.LANCZOS)


def header():
    """21:9。中央(セーフエリア)にロゴと一言。左右の端に、画面を飾りとして置く。"""
    W, H = 3840, 1646
    img = Image.new("RGBA", (W, H), BG + (255,))
    # 飾り(セーフエリアの外): 左に「見つける」、右に「朝の振り返り」
    img.alpha_composite(phone("01-discover.png", 760), (130, 330))
    img.alpha_composite(phone("04-morning.png", 760), (W - 130 - 760, 330))
    # 中央(セーフエリア x 1097..2743, y 493..1154)
    lg = logo(170)
    text = "寝落ちに向く番組を、AIが採点"
    font = ImageFont.truetype(BOLD, 92)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    tw = d.textlength(text, font=font)
    block = lg.height + 80 + 92
    top = (H - block) // 2
    img.alpha_composite(logo(170), ((W - lg.width) // 2, top))
    d.text(((W - tw) / 2, top + lg.height + 80), text, font=font, fill=FG)
    img.alpha_composite(layer)
    return img.convert("RGB"), (W, H, tw, lg.width)


def search_safe():
    """3:2(セーフエリア版)。大きな一言(セーフエリアの中)と、大きな1台。端末は下へはみ出す(飾り)。
    セーフエリア x 836..3004, y 765..1795。文字は、この中に収める。"""
    W, H = 3840, 2560
    img = Image.new("RGBA", (W, H), BG + (255,))

    # 光: 2台の間を中心にする
    gcx, gcy, r = 3140, 1500, 1300
    glow = Image.new("L", (W // 8, H // 8), 0)
    ImageDraw.Draw(glow).ellipse(((gcx - r) // 8, (gcy - r) // 8, (gcx + r) // 8, (gcy + r) // 8), fill=30)
    glow = glow.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BICUBIC)
    img.paste(Image.new("RGBA", (W, H), FG + (255,)), (0, 0), glow)

    def place(name, width, angle, cx, cy):
        ph = phone(name, width).rotate(angle, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(ph, (cx - ph.width // 2, cy - ph.height // 2)) if (cx - ph.width // 2) >= 0 and (cy - ph.height // 2) >= 0 \
            else img.alpha_composite(ph.crop((max(0, -(cx - ph.width // 2)), max(0, -(cy - ph.height // 2)), ph.width, ph.height)),
                                     (max(0, cx - ph.width // 2), max(0, cy - ph.height // 2)))

    # 手前: 見つける(下の端で切れる)
    place("01-discover.png", 1120, 0, 3140, 1760)

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    lg = logo(150)
    font = ImageFont.truetype(BOLD, 196)
    lines = ["寝落ちに向く", "ポッドキャストを", "AIが採点"]
    gap = 40
    block = lg.height + 100 + len(lines) * 196 + (len(lines) - 1) * gap
    top = 765 + (1030 - block) // 2
    x = 850
    img.alpha_composite(lg, (x, top))
    y = top + lg.height + 100
    for ln in lines:
        d.text((x, y), ln, font=font, fill=FG)
        y += 196 + gap
    img.alpha_composite(layer)
    print("search text block", x, top, "->", y - gap, "width", max(d.textlength(l, font=font) for l in lines))
    return img.convert("RGB")


def search():
    """3:2(全面版)。Apple の作例と同じく、画面全体を使う。文字は左の余白 約7%、端末は大きく、下へはみ出す。
    3:2 の専用素材を出すので、切り出しは起きない(セーフエリアは、1つの素材を複数の縦横比へ切り出すときの目安)。"""
    W, H = 3840, 2560
    img = Image.new("RGBA", (W, H), BG + (255,))
    ph = phone("01-discover.png", 1320)
    px, py = 2400, 330
    gcx, gcy, r = px + ph.width // 2, 1500, 1500
    glow = Image.new("L", (W // 8, H // 8), 0)
    ImageDraw.Draw(glow).ellipse(((gcx - r) // 8, (gcy - r) // 8, (gcx + r) // 8, (gcy + r) // 8), fill=30)
    glow = glow.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BICUBIC)
    img.paste(Image.new("RGBA", (W, H), FG + (255,)), (0, 0), glow)
    img.alpha_composite(ph, (px, py))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    lg = logo(190)
    font = ImageFont.truetype(BOLD, 248)
    lines = ["寝落ちに向く", "ポッドキャストを", "AIが採点"]
    gap = 54
    block = lg.height + 120 + len(lines) * 248 + (len(lines) - 1) * gap
    top = (H - block) // 2
    x = 270
    img.alpha_composite(lg, (x, top))
    y = top + lg.height + 120
    for ln in lines:
        d.text((x, y), ln, font=font, fill=FG)
        y += 248 + gap
    img.alpha_composite(layer)
    print("search(full) text right edge", x + max(d.textlength(l, font=font) for l in lines), "phone left", px)
    return img.convert("RGB")


OUT.mkdir(exist_ok=True)
h, info = header()
h.save(OUT / "header-3840x1646.png")
search().save(OUT / "search-3840x2560.png")
search_safe().save(OUT / "search-3840x2560-safe.png")
print("header", h.size, "text width", info[2], "logo width", info[3])
