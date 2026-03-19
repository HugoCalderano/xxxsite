import urllib.request
import urllib.error
import ssl
import os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

covers_to_download = {
    "ice-hotel": "https://upload.wikimedia.org/wikipedia/en/2/23/XXXTentacion_-_Ice_Hotel.png",
    "members-only": "https://upload.wikimedia.org/wikipedia/en/9/91/Members_Only_Vol.1_cover.jpg",
    "revenge": "https://upload.wikimedia.org/wikipedia/en/b/b5/XXXTentacion_-_Revenge.png",
    "17": "https://upload.wikimedia.org/wikipedia/en/8/87/XXXTentacion_17_Cover.jpg",
    "question": "https://upload.wikimedia.org/wikipedia/en/2/24/XXXTentacion_-_Question_Mark.png",
    "skins": "https://upload.wikimedia.org/wikipedia/en/5/52/XXXTentacion_-_Skins.png",
    "bvf": "https://upload.wikimedia.org/wikipedia/en/1/15/Bad_Vibes_Forever.png"
}

if not os.path.exists("img"):
    os.makedirs("img")

for album_id, url in covers_to_download.items():
    ext = url.split('.')[-1]
    filename = f"img/{album_id}.{ext}"
    print(f"Downloading {album_id} from {url}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx) as response:
            with open(filename, 'wb') as f:
                f.write(response.read())
        print(f"Saved {filename}")
    except Exception as e:
        print(f"Failed {album_id}: {e}")
