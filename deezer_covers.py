import urllib.request
import json
import ssl
import time

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    res = urllib.request.urlopen(req, context=ctx)
    return json.loads(res.read().decode())

def download_image(url, path):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    res = urllib.request.urlopen(req, context=ctx)
    with open(path, 'wb') as f:
        f.write(res.read())

valid_albums = {
    "17": "17",
    "question": "?",
    "skins": "SKINS",
    "bvf": "Bad Vibes Forever",
    "revenge": "Revenge",
    "members-only": "Members Only, Vol. 3" # We'll use Vol 3 cover for the grouped one or Vol 1
}

# we'll search exact matches on Deezer
for key, title in valid_albums.items():
    print(f"Searching Deezer for {title}...")
    q = urllib.parse.quote(f'artist:"XXXTentacion" album:"{title}"')
    url = f"https://api.deezer.com/search/album?q={q}&limit=1"
    
    try:
        data = fetch_json(url)
        if data.get("data") and len(data["data"]) > 0:
            cover_url = data["data"][0]["cover_xl"]
            print(f"Found cover for {title}: {cover_url}")
            download_image(cover_url, f"img/{key}.jpg")
        else:
            print(f"Not found: {title}")
    except Exception as e:
        print(f"Error {title}: {e}")
    time.sleep(1)

# For ice hotel (Not on Deezer officially), we use soundcloud art
try:
    print("Downloading Ice Hotel...")
    download_image("https://i1.sndcdn.com/artworks-000078860714-kmtf7j-t500x500.jpg", "img/ice-hotel.jpg")
except:
    pass

# For members-only we might want Vol 1 specifically
try:
    print("Downloading Members Only Vol 1...")
    download_image("https://i1.sndcdn.com/artworks-000114003006-lystst-t500x500.jpg", "img/members-only.jpg")
except:
    pass
    
print("All done!")
