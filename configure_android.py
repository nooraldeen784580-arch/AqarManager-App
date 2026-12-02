import json
import shutil
from pathlib import Path

APP_NAME = "عمارة أم يحيى"
APP_ID = "com.umyahya.building"

def main():
    root = Path(__file__).resolve().parent
    icon_src = root / "icon.png"
    www_icon = root / "www" / "icon.png"
    if not icon_src.exists() and www_icon.exists():
        shutil.copyfile(www_icon, icon_src)

    cap_file = root / "capacitor.config.json"
    if cap_file.exists():
        data = json.loads(cap_file.read_text(encoding="utf-8"))
        data["appName"] = APP_NAME
        data["appId"] = APP_ID
        data["webDir"] = "www"
        cap_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    strings_xml = root / "android" / "app" / "src" / "main" / "res" / "values" / "strings.xml"
    if strings_xml.exists():
        content = strings_xml.read_text(encoding="utf-8")
        content = content.replace("إدارة العمائر", APP_NAME).replace("AqarManager", APP_NAME)
        strings_xml.write_text(content, encoding="utf-8")

    if icon_src.exists() and (root / "android").exists():
        for folder in ["mipmap-mdpi", "mipmap-hdpi", "mipmap-xhdpi", "mipmap-xxhdpi", "mipmap-xxxhdpi", "drawable"]:
            target_dir = root / "android" / "app" / "src" / "main" / "res" / folder
            if target_dir.exists():
                for fname in ["ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png", "splash.png"]:
                    dest = target_dir / fname
                    if dest.parent.exists():
                        shutil.copyfile(icon_src, dest)

    print(f"Configured Android project for: {APP_NAME} ({APP_ID})")

if __name__ == "__main__":
    main()
