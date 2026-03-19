import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ALBUM_JS_PATH = ROOT / "albumData.js"
OUTPUT_PATH = ROOT / "data" / "albums.json"


def extract_json_block(js_text: str) -> str:
    match = re.search(r"const\s+ALBUMS\s*=\s*(\[.*\])\s*;\s*window\.ALBUMS", js_text, re.DOTALL)
    if not match:
        raise ValueError("Could not locate ALBUMS array in albumData.js")
    return match.group(1)


def main() -> None:
    js_text = ALBUM_JS_PATH.read_text(encoding="utf-8")
    albums_json_text = extract_json_block(js_text)
    albums = json.loads(albums_json_text)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(albums, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(albums)} albums to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
