import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "albums.json"
APPROVED_PATH = ROOT / "data" / "approved.json"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    if not DATA_PATH.exists():
        print(f"Missing {DATA_PATH}")
        return 1
    if not APPROVED_PATH.exists():
        print(f"Missing {APPROVED_PATH}")
        return 1

    albums: list[dict[str, Any]] = load_json(DATA_PATH)
    approved: dict[str, Any] = load_json(APPROVED_PATH)

    album_index = {a["id"]: a for a in albums}
    applied = 0

    for change in approved.get("albums", []):
        album_id = change.get("albumId")
        field = change.get("field")
        value = change.get("value")
        album = album_index.get(album_id)
        if album is None or field not in {"cover", "name", "year"}:
            continue
        album[field] = value
        applied += 1

    for change in approved.get("songs", []):
        album_id = change.get("albumId")
        song_index = int(change.get("songIndex", 0))
        field = change.get("field")
        value = change.get("value")
        album = album_index.get(album_id)
        if album is None or song_index <= 0 or field not in {"title", "duration", "youtubeId", "lyrics"}:
            continue
        songs = album.get("songs", [])
        if song_index > len(songs):
            continue
        songs[song_index - 1][field] = value
        applied += 1

    DATA_PATH.write_text(json.dumps(albums, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Applied {applied} approved changes into {DATA_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
