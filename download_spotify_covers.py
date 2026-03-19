import urllib.request
import ssl
import os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

headers = {
    'User-Agent': 'Mozilla/5.0'
}

covers = {
    "members-only": "https://i.scdn.co/image/ab67616d0000b273645dcda1b38f1e19b27da917",
    "revenge": "https://i.scdn.co/image/ab67616d0000b273b4001b6af53c30620ed1a34b",
    "17": "https://i.scdn.co/image/ab67616d0000b273932cfda0a5e78347f3ae0f6c",
    "question": "https://i.scdn.co/image/ab67616d0000b2730b207e78438db1a38a9d18b3",
    "skins": "https://i.scdn.co/image/ab67616d0000b273f5505e6bca9564c74070a920",
    "bvf": "https://i.scdn.co/image/ab67616d0000b273299778ce13ad3667bbd56b46"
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
