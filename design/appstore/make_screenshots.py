"""App Store 用の宣伝画像(1320x2868)。地の色の上に見出しと、端末の枠に入れた実画面を置く。
実行: python3 design/appstore/make_screenshots.py(Pillow が要る)"""
import glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/appstore-screenshots/sample"   # 架空の番組(SampleData)で撮った実画面
OUT = ROOT / "docs/appstore-screenshots/store"
W, H = 1320, 2868
BG = (23, 28, 51)          # design/tokens.json の logo-bg #171C33
FG = (217, 220, 234)       # logo-fg #D9DCEA
FONT = glob.glob("/System/Library/Fonts/ヒラギノ角ゴシック W7.ttc")[0]

SHOTS = [
    ("01-discover.png", "眠りやすい番組を\nAIがピックアップ"),
    ("02-detail.png", "眠れそうな理由まで、\nAIが教えます"),
    ("03-player.png", "あなたに合った番組と、\nおやすみなさい"),
    ("04-morning.png", "寝落ちまでの時間を\n睡眠データから記録"),
]

BEZEL = 26
PHONE_W = 1200
PHONE_TOP = 640
SCREEN_W = PHONE_W - 2 * BEZEL


def rounded_mask(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m


def build(name, headline):
    shot = Image.open(SRC / name).convert("RGB")
    sh = round(shot.height * SCREEN_W / shot.width)
    shot = shot.resize((SCREEN_W, sh), Image.LANCZOS)
    ph = sh + 2 * BEZEL
    scale = 4  # 枠はなめらかにするため、大きく描いて縮める
    frame = Image.new("RGBA", (PHONE_W * scale, ph * scale), (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((0, 0, PHONE_W * scale - 1, ph * scale - 1), 190 * scale, fill=(176, 180, 190))
    d.rounded_rectangle((9 * scale, 9 * scale, (PHONE_W - 9) * scale - 1, (ph - 9) * scale - 1), 181 * scale, fill=(14, 15, 19))
    frame = frame.resize((PHONE_W, ph), Image.LANCZOS)
    r = 160
    frame.paste(shot, (BEZEL, BEZEL), rounded_mask(shot.size, r))
    img = Image.new("RGB", (W, H), BG)
    img.paste(frame, ((W - PHONE_W) // 2, PHONE_TOP), frame)
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 100)
    d.multiline_text((W // 2, 330), headline, font=font, fill=FG, anchor="mm", align="center", spacing=30)
    img.save(OUT / name.replace(".png", "-store.png"))


OUT.mkdir(exist_ok=True)
for n, h in SHOTS:
    build(n, h)

# 6.3 インチ用(1206×2622)。6.9 インチの版を縮小する(縦横比はほぼ同じ)。
OUT63 = ROOT / "docs/appstore-screenshots/store-6.3"
OUT63.mkdir(exist_ok=True)
for f in sorted(OUT.glob("*-store.png")):
    Image.open(f).convert("RGB").resize((1206, 2622), Image.LANCZOS).save(OUT63 / f.name)
