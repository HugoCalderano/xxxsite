import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT_PATH = ROOT / "data" / "albums.json"
OUTPUT_PATH = ROOT / "albumData.js"


def main() -> None:
    albums = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    payload = json.dumps(albums, ensure_ascii=False, indent=2)
    output = f"const ALBUMS = {payload};\n\nwindow.ALBUMS = ALBUMS;\n"
    OUTPUT_PATH.write_text(output, encoding="utf-8")
    print(f"Built {OUTPUT_PATH} from {INPUT_PATH}")


if __name__ == "__main__":
    main()
