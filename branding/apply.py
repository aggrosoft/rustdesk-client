"""Apply Aggrosoft's visual identity to a checked-out RustDesk OSS source tree.

No connection, permission, authentication, consent, IPC or update logic is changed.
"""
from pathlib import Path
from io import BytesIO
import argparse
import urllib.request
from PIL import Image, ImageDraw, ImageOps

LOGO_URL = "https://aggrosoft.de/media/6f/09/ff/1785489324/aggrosoft%20logo3.png?ts=1785489324"
BRAND_LIME = "#9AC31C"
BRAND_NAVY = "#060F18"
# Darker brand green for UI controls with white foreground text.
UI_GREEN = "587800"

def replace_once(path, old, new):
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise RuntimeError(f"Review upstream branding changes: {path}, {old}")
    path.write_text(text.replace(old, new), encoding="utf-8")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--logo", type=Path, help="Optional reviewed local copy of the official company logo")
    args = parser.parse_args()
    source = args.source.resolve()
    assets = source / "flutter/assets"
    if args.logo:
        data = args.logo.read_bytes()
    else:
        with urllib.request.urlopen(LOGO_URL, timeout=30) as response:
            data = response.read(5_000_001)
    if len(data) > 5_000_000:
        raise RuntimeError("Logo is unexpectedly large")
    with Image.open(BytesIO(data)) as opened:
        if opened.format != "PNG" or opened.size != (953, 225):
            raise RuntimeError("Official logo asset changed; review before building")
        logo = opened.convert("RGBA")
    # Preserve the original logo artwork on its familiar dark website surface.
    banner = Image.new("RGBA", (600, 144), BRAND_NAVY)
    resized = ImageOps.contain(logo, (552, 120), Image.Resampling.LANCZOS)
    banner.alpha_composite(resized, ((600-resized.width)//2, (144-resized.height)//2))
    for name in ("logo.png", "logo_light.png", "logo_dark.png"):
        banner.save(assets / name)

    # A legible companion app icon: monitor and A monogram. The original
    # horizontal wordmark is retained in the application, not squeezed into an ICO.
    icon = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)
    draw.rounded_rectangle((20, 20, 492, 492), radius=104, fill=BRAND_NAVY)
    draw.rounded_rectangle((81, 100, 431, 356), radius=33, outline=BRAND_LIME, width=27)
    draw.line([(256,356),(256,413)], fill=BRAND_LIME, width=24)
    draw.rounded_rectangle((179,399,333,425), radius=12, fill=BRAND_LIME)
    draw.line([(180,290),(256,152),(332,290)], fill=BRAND_LIME, width=29, joint="curve")
    draw.line([(211,241),(301,241)], fill=BRAND_LIME, width=25)
    icon.save(assets / "icon.png")
    icon.save(source / "flutter/windows/runner/resources/app_icon.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
    theme = source / "flutter/lib/common.dart"
    for old, new in [
        ("accent = Color(0xFF0071FF)", f"accent = Color(0xFF{UI_GREEN})"),
        ("accent50 = Color(0x770071FF)", f"accent50 = Color(0x77{UI_GREEN})"),
        ("accent80 = Color(0xAA0071FF)", f"accent80 = Color(0xAA{UI_GREEN})"),
        ("button = Color(0xFF2C8CFF)", f"button = Color(0xFF{UI_GREEN})"),
    ]:
        replace_once(theme, old, new)
    resource = source / "flutter/windows/runner/Runner.rc"
    replace_once(resource, '"RustDesk Remote Desktop"', '"Aggrosoft Fernwartung (RustDesk)"')
    replace_once(resource, '"ProductName", "RustDesk"', '"ProductName", "Aggrosoft Fernwartung (RustDesk)"')
    print("Brand assets updated; original RustDesk functionality and identification preserved.")

if __name__ == "__main__":
    main()
