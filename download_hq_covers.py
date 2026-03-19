import urllib.request
import ssl
import os

# Disable SSL verification for development
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

covers = {
    "members-only": "https://images.genius.com/00140d3a5ce3909796e680877968434a.1000x1000x1.jpg",
    "revenge": "https://images.genius.com/b4b744d67354964177402633005a9630.1000x1000x1.jpg",
    "17": "https://images.genius.com/f9408696b055931668e1694f268f6a91.1000x1000x1.jpg",
    "question": "https://images.genius.com/978082987a020dc68436cd9384789066.1000x1000x1.jpg",
    "skins": "https://images.genius.com/ed9e2d7681580f8371302d99d3d3a95d.1000x1000x1.jpg",
    "bvf": "https://images.genius.com/62804561081e741869e5d6d3d65b7964.1000x1000x1.jpg"
}

if not os.path.exists("img"):
    os.makedirs("img")

for album_id, url in covers.items():
    filename = f"img/{album_id}.jpg"
    print(f"Downloading {album_id}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx) as response:
            with open(filename, 'wb') as f:
                f.write(response.read())
        print(f"Successfully saved {filename}")
    except Exception as e:
        print(f"Failed to download {album_id}: {e}")

print("Done.")
