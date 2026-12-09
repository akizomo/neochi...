"""X(SNS)用の紹介画像(1600x900)。実在の番組が出た実画面を3枚、1枚にまとめる。
実画面は docs/appstore-screenshots/real/(シミュレータで、サーバーの実データを撮ったもの)。
撮るのは、提出する版(release/1.0-submission)のアプリで。未公開の機能(プレミアム: 寝落ちグラフ、本編から始める など)を写さない。
**SNS 専用。App Store の宣伝画像には使わない**(第三者の画像・名前。ガイドライン 5.2)。
実行: python3 design/appstore/make_sns.py(Pillow が要る)"""
import glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/appstore-screenshots/real"
OUT = ROOT / "docs/appstore-screenshots/sns"
LOGO = ROOT / "design/brand/png/wordmark-on-dark@2x.png"
W, H = 2000, 1125
BG = (23, 28, 51)          # logo-bg #171C33
FG = (217, 220, 234)       # logo-fg #D9DCEA
SUB = (217, 220, 234, 165)
LIGHT = glob.glob("/System/Library/Fonts/ヒラギノ角ゴシック W7.ttc")[0]
REG = glob.glob("/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc")[0]

# 左から (画面, 見出し)。見出しは App Store の画像(make_screenshots.py の SHOTS)と同じ文言にする。同じ大きさ・同じ高さで並べ、下は画面の外へ切る。
PHONES = [
    ("01-discover.png", "眠りやすい番組を\nAIがピックアップ"),
    ("02-detail.png", "眠れそうな理由まで、\nAIが教えます"),
    ("03-player.png", "あなたに合った番組と、\nおやすみなさい"),
    ("04-morning.png", "寝落ちまでの時間を\n睡眠データから記録"),
]
PHONE_W = 440
PHONE_TOP = 335
CAPTION_Y = 212  # 見出し(2行)の中心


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
    s = 4  # 枠はなめらかにするため、大きく描いて縮める
    frame = Image.new("RGBA", (phone_w * s, ph * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((0, 0, phone_w * s - 1, ph * s - 1), 190 * k * s, fill=(176, 180, 190))
    e = 9 * k * s
    d.rounded_rectangle((e, e, phone_w * s - e - 1, ph * s - e - 1), 181 * k * s, fill=(14, 15, 19))
    frame = frame.resize((phone_w, ph), Image.LANCZOS)
    frame.paste(shot, (bezel, bezel), rounded_mask(shot.size, round(160 * k)))
    return frame


img = Image.new("RGBA", (W, H), BG + (255,))

col = W // len(PHONES)
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)
font = ImageFont.truetype(LIGHT, 40)
for i, (name, caption) in enumerate(PHONES):
    cx = col * i + col // 2
    img.alpha_composite(phone(name, PHONE_W), (cx - PHONE_W // 2, PHONE_TOP))
    d.multiline_text((cx, CAPTION_Y), caption, font=font, fill=FG, anchor="mm", align="center", spacing=16)
img.alpha_composite(layer)

# 一番上の中央にロゴ
logo = Image.open(LOGO).convert("RGBA")
logo = logo.resize((round(logo.width * 42 / logo.height), 42), Image.LANCZOS)
img.alpha_composite(logo, ((W - logo.width) // 2, 48))

OUT.mkdir(exist_ok=True)
img.convert("RGB").save(OUT / "x-launch.png")
