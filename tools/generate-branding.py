"""Export the RackForge store artwork from the panel photograph."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "plugin/package"
TITLE = "RF-Comp"
ACCENT = "#F5AB80"
DARK = "#241B19"


def make_icon():
    icon = Image.new("RGB", (512, 512), DARK)
    draw = ImageDraw.Draw(icon)
    draw.rounded_rectangle((23, 23, 489, 489), radius=77, outline=ACCENT, width=9)
    draw.arc((79, 146, 433, 501), start=208, end=332, fill=ACCENT, width=24)
    draw.line((256, 343, 333, 184), fill="#FFF2D9", width=23)
    draw.ellipse((231, 319, 281, 369), fill=ACCENT)
    return icon


def main():
    output = PACKAGE / "branding"
    make_icon().save(output / "icon.png")
    source = Image.open(PACKAGE / "web" / "room-art.webp").convert("RGB")
    for filename, size, point in [
        ("banner.png", (1600, 400), 100),
        ("splash.png", (1920, 1080), 122),
    ]:
        art = ImageOps.fit(source, size, method=Image.Resampling.LANCZOS)
        font = ImageFont.truetype(str(Path(__file__).with_name("BarlowSemiCondensed-SemiBold.ttf")), point)
        draw = ImageDraw.Draw(art)
        x, y = size[0] // 16, size[1] // 2
        draw.line((x, y - point * .65, x + point * .6, y - point * .65), fill=ACCENT, width=5)
        draw.text((x, y + point * .04), TITLE, font=font, fill="#FFF3DD", anchor="lm",
                  stroke_width=1, stroke_fill=DARK)
        art.save(output / filename, optimize=True)


if __name__ == "__main__":
    main()
