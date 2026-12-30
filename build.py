"""Build release zips from this folder.

    python build.py            -> dist/yahoo-search-hide-ai-chromium-<v>.zip  (Chrome, Edge, Brave, Opera, Arc)
                                  dist/yahoo-search-hide-ai-firefox-<v>.zip   (Firefox 121+)

The folder itself is the Chromium build: load it with "Load unpacked" while
developing. Firefox gets a rewritten manifest with a gecko id.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
NAME = "yahoo-search-hide-ai"
FILES = ["manifest.json", "hide-ai.css", "LICENSE"]
DIRS = ["_locales"]
ICONS = ["icons/icon-16.png", "icons/icon-32.png", "icons/icon-48.png", "icons/icon-128.png"]
GECKO_ID = "yahoo-search-hide-ai@flozium.com"


def firefox_manifest(m):
    m = json.loads(json.dumps(m))
    m.pop("minimum_chrome_version", None)
    m["browser_specific_settings"] = {
        "gecko": {
            "id": GECKO_ID,
            "strict_min_version": "121.0",  # CSS :has()
            "data_collection_permissions": {"required": ["none"]},
            # Firefox installs updates listed here once packages are Mozilla-signed.
            "update_url": "https://flozium.com/api/extensions/yahoo-search-hide-ai/firefox-updates.json",
        }
    }
    return m


def collect():
    paths = [ROOT / f for f in FILES + ICONS]
    for d in DIRS:
        paths += sorted(p for p in (ROOT / d).rglob("*") if p.is_file())
    missing = [str(p.relative_to(ROOT)) for p in paths if not p.exists()]
    if missing:
        sys.exit("missing files: " + ", ".join(missing))
    return paths


def write_zip(target, paths, manifest):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in paths:
            rel = p.relative_to(ROOT).as_posix()
            if rel == "manifest.json":
                z.writestr(rel, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
            else:
                z.write(p, rel)
    print(f"  {target.relative_to(ROOT)}  ({max(target.stat().st_size // 1024, 1)} KB)")


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    DIST.mkdir(exist_ok=True)
    paths = collect()
    print(f"Building {NAME} v{version}")
    write_zip(DIST / f"{NAME}-chromium-{version}.zip", paths, manifest)
    write_zip(DIST / f"{NAME}-firefox-{version}.zip", paths, firefox_manifest(manifest))


if __name__ == "__main__":
    main()
