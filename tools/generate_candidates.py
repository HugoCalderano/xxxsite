import json
import re
import ssl
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "albums.json"
OUT_PATH = ROOT / "data" / "candidates.json"
YOUTUBE_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE


def fetch_text(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
    )
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=8) as resp:
            return resp.read().decode("utf-8", errors="ignore")
    except Exception:
        return ""


def get_yt_candidate(query: str) -> tuple[str, float, str]:
    html = fetch_text("https://www.youtube.com/results?search_query=" + urllib.parse.quote(query))
    match = re.search(r'"videoId":"([A-Za-z0-9_-]{11})"', html)
    if not match:
        return "", 0.0, "No YouTube result"
    return match.group(1), 0.72, "Top YouTube search result"


def get_itunes_cover_candidate(artist: str, album: str) -> tuple[str, float, str]:
    term = urllib.parse.quote(f"{artist} {album}")
    url = f"https://itunes.apple.com/search?term={term}&entity=album&limit=1"
    raw = fetch_text(url)
    if not raw:
        return "", 0.0, "No iTunes response"
    try:
        data = json.loads(raw)
        results = data.get("results", [])
        if not results:
            return "", 0.0, "No iTunes album match"
        art = results[0].get("artworkUrl100", "")
        if not art:
            return "", 0.0, "No iTunes artwork field"
        hq = art.replace("100x100bb", "1200x1200bb")
        return hq, 0.78, "iTunes first album artwork"
    except Exception:
        return "", 0.0, "Invalid iTunes JSON"


def main() -> None:
    albums: list[dict[str, Any]] = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    candidates: dict[str, Any] = {"generatedAt": None, "albums": [], "songs": []}

    # Keep generatedAt deterministic unless user wants timestamps in future.
    candidates["generatedAt"] = "manual-run"

    for album in albums:
        album_id = album.get("id", "")
        album_name = album.get("name", "")
        cover = str(album.get("cover", ""))
        cover_path = ROOT / cover

        if not cover or not cover_path.exists():
            cover_url, conf, reason = get_itunes_cover_candidate("XXXTENTACION", album_name)
            if cover_url:
                candidates["albums"].append(
                    {
                        "albumId": album_id,
                        "field": "cover",
                        "proposedValue": cover_url,
                        "confidence": conf,
                        "reason": reason,
                        "source": "itunes",
                    }
                )

        for song_idx, song in enumerate(album.get("songs", []), start=1):
            title = str(song.get("title", ""))
            youtube_id = str(song.get("youtubeId", ""))
            if not YOUTUBE_ID_RE.match(youtube_id):
                query = f"XXXTENTACION {title} official audio"
                yt_candidate, conf, reason = get_yt_candidate(query)
                if yt_candidate:
                    candidates["songs"].append(
                        {
                            "albumId": album_id,
                            "songIndex": song_idx,
                            "songTitle": title,
                            "field": "youtubeId",
                            "proposedValue": yt_candidate,
                            "confidence": conf,
                            "reason": reason,
                            "source": "youtube-search",
                        }
                    )

    OUT_PATH.write_text(json.dumps(candidates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote candidates to {OUT_PATH}")
    print(f"Album candidates: {len(candidates['albums'])}")
    print(f"Song candidates: {len(candidates['songs'])}")


if __name__ == "__main__":
    main()
