import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "albums.json"
IMG_DIR = ROOT / "img"

YOUTUBE_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
DURATION_RE = re.compile(r"^[0-9]{1,2}:[0-5][0-9]$")


def normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().lower()


def make_track_id(album_id: str, title: str, index: int) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "-", normalize_text(title)).strip("-")
    return f"{album_id}:{index:02d}:{normalized}"


def validate_structure(albums: Any) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(albums, list):
        return ["Root must be an array of albums."], warnings

    seen_album_ids: set[str] = set()
    seen_track_ids: set[str] = set()
    seen_youtube_ids: dict[str, list[str]] = {}

    for album in albums:
        album_id = album.get("id")
        album_name = album.get("name")
        cover = album.get("cover")
        songs = album.get("songs")

        if not album_id or not isinstance(album_id, str):
            errors.append("Album with missing/invalid id found.")
            continue

        if album_id in seen_album_ids:
            errors.append(f"Duplicate album id: {album_id}")
        seen_album_ids.add(album_id)

        if not isinstance(album_name, str) or not album_name.strip():
            errors.append(f"{album_id}: missing album name")

        if not isinstance(songs, list) or not songs:
            errors.append(f"{album_id}: songs must be a non-empty array")
            continue

        if not isinstance(cover, str) or not cover.strip():
            errors.append(f"{album_id}: missing cover path")
        else:
            cover_path = ROOT / cover
            if not cover_path.exists():
                warnings.append(f"{album_id}: cover file not found -> {cover}")

        local_titles: set[str] = set()
        for idx, song in enumerate(songs, start=1):
            title = song.get("title", "")
            duration = song.get("duration", "")
            youtube_id = song.get("youtubeId", "")
            lyrics = song.get("lyrics", "")
            track_id = song.get("trackId") or make_track_id(album_id, title, idx)

            if not isinstance(title, str) or not title.strip():
                errors.append(f"{album_id}#{idx}: missing title")
                continue

            title_key = normalize_text(title)
            if title_key in local_titles:
                warnings.append(f"{album_id}: duplicate title in same album -> {title}")
            local_titles.add(title_key)

            if not isinstance(duration, str) or not DURATION_RE.match(duration):
                warnings.append(f"{album_id}/{title}: suspicious duration -> {duration}")

            if youtube_id and not YOUTUBE_ID_RE.match(str(youtube_id)):
                warnings.append(f"{album_id}/{title}: invalid youtubeId -> {youtube_id}")

            seen_youtube_ids.setdefault(str(youtube_id), []).append(f"{album_id}/{title}")

            if not isinstance(lyrics, str) or not lyrics.strip():
                warnings.append(f"{album_id}/{title}: empty lyrics")
            elif lyrics.strip().lower() == "lyrics not available yet.":
                warnings.append(f"{album_id}/{title}: placeholder lyrics")

            if track_id in seen_track_ids:
                errors.append(f"Duplicate trackId detected: {track_id}")
            seen_track_ids.add(track_id)

    for yt_id, refs in seen_youtube_ids.items():
        if yt_id and len(refs) > 1:
            warnings.append(f"youtubeId reused ({yt_id}) -> {', '.join(refs)}")

    return errors, warnings


def main() -> int:
    if not DATA_PATH.exists():
        print(f"ERROR: missing file {DATA_PATH}")
        return 1

    albums = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    errors, warnings = validate_structure(albums)

    if errors:
        print("Validation errors:")
        for err in errors:
            print(f"- {err}")

    if warnings:
        print("Validation warnings:")
        for warning in warnings:
            print(f"- {warning}")

    if not errors and not warnings:
        print("Validation passed: no issues found.")
    elif not errors:
        print("Validation passed with warnings.")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
