"""Apply Aggrosoft's visual identity to a checked-out RustDesk OSS source tree.

No connection, permission, authentication or consent logic is changed.
Visible titles and their existing window lookup labels stay consistent; the
upstream release notice points to Aggrosoft rather than the stock installer.
"""
from pathlib import Path
from io import BytesIO
import argparse
from PIL import Image, ImageOps

LOGO_PATH = Path(__file__).resolve().parent / "aggrosoft-logo.png"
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
    parser.add_argument("--logo", type=Path, default=LOGO_PATH, help="Local, versioned logo asset")
    args = parser.parse_args()
    source = args.source.resolve()
    assets = source / "flutter/assets"
    data = args.logo.read_bytes()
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

    # Use the actual company emblem from the supplied horizontal wordmark.
    emblem = logo.crop((0, 0, 215, 225))
    emblem = emblem.crop(emblem.getbbox())
    icon = Image.new("RGBA", (512, 512), BRAND_NAVY)
    mark = ImageOps.contain(emblem, (426, 426), Image.Resampling.LANCZOS)
    icon.alpha_composite(mark, ((512-mark.width)//2, (512-mark.height)//2))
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
    replace_once(source / "flutter/lib/common.dart", "primary: Colors.blue, secondary: accent, background: grayBg", "primary: accent, secondary: accent, background: grayBg")
    replace_once(source / "flutter/lib/common.dart", "primary: Colors.blue,\n      secondary: accent,", "primary: Color(0xFF9AC31C),\n      secondary: accent,")
    replace_once(source / "flutter/lib/common.dart", "idColor = Color(0xFF00B6F0)", "idColor = Color(0xFF719B00)")
    replace_once(source / "flutter/lib/common.dart", "final name = bind.mainGetAppNameSync();", "const name = 'Aggrosoft Fernwartung (RustDesk)';")
    replace_once(source / "flutter/lib/desktop/widgets/tabbar_widget.dart", "unSelectedTabIconColor: Color.fromARGB(255, 162, 203, 241)", "unSelectedTabIconColor: Color.fromARGB(255, 105, 124, 66)")
    replace_once(source / "flutter/lib/desktop/widgets/tabbar_widget.dart", "static const dark = TabbarTheme(\n      selectedTabIconColor: MyTheme.accent,\n      unSelectedTabIconColor: Color.fromARGB(255, 30, 65, 98),", "static const dark = TabbarTheme(\n      selectedTabIconColor: Color(0xFF9AC31C),\n      unSelectedTabIconColor: Color.fromARGB(255, 158, 174, 125),")
    replace_once(source / "flutter/lib/desktop/widgets/tabbar_widget.dart", "\"RustDesk\",\n                              style: TextStyle(fontSize: 13)", "\"Aggrosoft Fernwartung (RustDesk)\",\n                              style: TextStyle(fontSize: 13)")
    replace_once(source / "flutter/lib/main.dart", ": bind.mainGetAppNameSync(),\n          theme: MyTheme.lightTheme,", ": 'Aggrosoft Fernwartung (RustDesk)',\n          theme: MyTheme.lightTheme,")
    replace_once(source / "flutter/windows/runner/main.cpp", "  // Uri links dispatch\n  HWND hwnd", "  // The display title and existing window lookup must agree.\n  app_name = L\"Aggrosoft Fernwartung (RustDesk)\";\n\n  // Uri links dispatch\n  HWND hwnd")
    replace_once(source / "src/core_main.rs", "&crate::platform::FLUTTER_RUNNER_WIN32_WINDOW_CLASS,\n            &crate::get_app_name(),", "&crate::platform::FLUTTER_RUNNER_WIN32_WINDOW_CLASS,\n            \"Aggrosoft Fernwartung (RustDesk)\",")
    replace_once(source / "flutter/lib/desktop/pages/desktop_home_page.dart", "      final isToUpdate = (isWindows || isMacOS) && bind.mainIsInstalled();\n      String btnText = isToUpdate ? 'Update' : 'Download';\n      GestureTapCallback onPressed = () async {\n        final Uri url = Uri.parse('https://rustdesk.com/download');\n        await launchUrl(url);\n      };\n      if (isToUpdate) {\n        onPressed = () {\n          handleUpdate(updateUrl);\n        };\n      }\n      return buildInstallCard(\n          \"Status\",\n          \"${translate(\"new-version-of-{${bind.mainGetAppNameSync()}}-tip\")} (${bind.mainGetNewVersion()}).\",\n          btnText,\n          onPressed,\n          closeButton: true,\n          help: isToUpdate ? 'Changelog' : null,\n          link: isToUpdate\n              ? 'https://github.com/rustdesk/rustdesk/releases/tag/${bind.mainGetNewVersion()}'\n              : null);\n    }\n", "      // Preserve the upstream version notice; obtain the branded client\n      // only through Aggrosoft. Never install the stock upstream download.\n      return buildInstallCard(\n          \"Status\",\n          \"${translate(\"new-version-of-{RustDesk}-tip\")} (${bind.mainGetNewVersion()}).\\nAggrosoft-Update: remote.aggrosoft.de\",\n          'Aggrosoft',\n          () async => launchUrl(Uri.parse('https://remote.aggrosoft.de/')),\n          closeButton: true,\n          isBrandUpdate: true,\n          help: 'Changelog',\n          link: 'https://github.com/rustdesk/rustdesk/releases/tag/${bind.mainGetNewVersion()}');\n    }\n")
    replace_once(source / "flutter/lib/desktop/pages/desktop_home_page.dart", "String? closeOption}) {", "String? closeOption,\n      bool isBrandUpdate = false}) {")
    replace_once(source / "flutter/lib/desktop/pages/desktop_home_page.dart", "colors: [\n                  Color.fromARGB(255, 226, 66, 188),\n                  Color.fromARGB(255, 244, 114, 124),\n                ],", "colors: isBrandUpdate\n                    ? [Color(0xFF060F18), Color(0xFF374F0C)]\n                    : [\n                        Color.fromARGB(255, 226, 66, 188),\n                        Color.fromARGB(255, 244, 114, 124),\n                      ],")
    replace_once(source / "flutter/windows/runner/Runner.rc", "\"CompanyName\", \"Purslane Tech Pte. Ltd.\"", "\"CompanyName\", \"Aggrosoft GmbH\"")
    print("Aggrosoft visual assets and reviewed update link applied; original access controls preserved.")

if __name__ == "__main__":
    main()
