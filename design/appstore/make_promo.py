"""紹介サイト用の横長の画像(1920x1080)。Tsukutta などのギャラリー向け。
左に見出し、右に端末の枠に入れた実画面を置く。実在の番組が写るので、SNS・紹介サイト専用(App Store の宣伝画像には使わない。ガイドライン 5.2)。
実行: python3 design/appstore/make_promo.py(Pillow が要る)"""
import glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/appstore-screenshots/real"   # 実在の番組が出た実画面(シミュレータで実データを撮ったもの)
OUT = ROOT / "docs/appstore-screenshots/promo"
LOGO = ROOT / "design/brand/png/wordmark-on-dark@2x.png"
W, H = 1920, 1080
BG = (23, 28, 51)          # logo-bg #171C33
FG = (217, 220, 234)       # logo-fg #D9DCEA
SUB = (217, 220, 234, 165)
FAINT = (217, 220, 234, 90)
LIGHT = glob.glob("/System/Library/Fonts/ヒラギノ角ゴシック W7.ttc")[0]
REG = glob.glob("/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc")[0]

# (ファイル名, 使う画面, 見出し, 説明)
SLIDES = [
    ("01-cover.png", ["01-discover.png", "03-player.png"],
     "寝落ちに向く番組を、\n探す。",
     "実在のポッドキャスト番組を、AIで解析。\n話す速さ、音量、起伏から、Z・ZZ・ZZZ の3段階に。"),
    ("02-discover.png", ["01-discover.png"],
     "眠りやすい番組を、\nAIがピックアップ。",
     "いま配信中の番組に、評点をつけています。\n寝落ち用の上位を、一覧で見られます。"),
    ("03-detail.png", ["02-detail.png"],
     "眠れそうな理由まで、\nAIが教えます。",
     "起伏の少なさ、耳のゆるさ、程よい興味。\nなぜその点なのかを、グラフと一言で。"),
    ("04-player.png", ["03-player.png"],
     "あなたに合った番組と、\nおやすみなさい。",
     "画像と時間だけの、静かな夜の画面。\n15秒の戻し・送りと、スリープタイマーつき。"),
]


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


def build(out, shots, headline, body, index):
    img = Image.new("RGBA", (W, H), BG + (255,))
    # 右寄りに、ほのかな光
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((1080, 60, 1880, 1020), fill=26)
    glow = glow.resize((W // 8, H // 8)).resize((W, H), Image.BICUBIC)
    img.paste(Image.new("RGBA", (W, H), FG + (255,)), (0, 0), glow)

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # 透明度を効かせるため、文字は別の層に描く
    d = ImageDraw.Draw(layer)
    x = 150
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.resize((round(logo.width * 52 / logo.height), 52), Image.LANCZOS)
    img.alpha_composite(logo, (x, 110))

    d.text((x, 300), "PODCAST × SLEEP · iPhone", font=ImageFont.truetype(REG, 22), fill=FAINT)
    d.multiline_text((x, 360), headline, font=ImageFont.truetype(LIGHT, 84), fill=FG, spacing=34)
    d.multiline_text((x, 640), body, font=ImageFont.truetype(REG, 32), fill=SUB, spacing=22)
    d.text((x, 940), f"0{index} / 0{len(SLIDES)}", font=ImageFont.truetype(REG, 20), fill=FAINT)
    img.alpha_composite(layer)

    if len(shots) == 2:
        back = phone(shots[1], 400)
        front = phone(shots[0], 440)
        img.alpha_composite(back, (1440, 150))
        img.alpha_composite(front, (1090, 90))
    else:
        p = phone(shots[0], 440)
        img.alpha_composite(p, (1240, 90))
    img.convert("RGB").save(OUT / out)


OUT.mkdir(exist_ok=True)
for i, (out, shots, head, body) in enumerate(SLIDES, 1):
    build(out, shots, head, body, i)
