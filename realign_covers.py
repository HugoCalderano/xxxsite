import urllib.request
import ssl
import os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

headers = {'User-Agent': 'Mozilla/5.0'}

# Definitive URLs verified via browser extraction
covers = {
    "members-only.jpg": "https://i.scdn.co/image/ab67616d0000b273628b87033dd11b08dd9c09ae",
    "revenge.jpg": "https://i.scdn.co/image/ab67616d0000b2735485ea186d6971e18fabcc2f",
    "17.jpg": "https://i.scdn.co/image/ab67616d0000b273203c89bd4391468eea4cc3f5",
    "question.jpg": "https://i.scdn.co/image/ab67616d0000b273806c160566580d6335d1f16c",
    "skins.jpg": "https://i.scdn.co/image/ab67616d0000b273da9e59639a9759d8952890c6",
    "bvf.jpg": "https://i.scdn.co/image/ab67616d0000b273fa96fd3251629605bb59345d"
}

if not os.path.exists("img"):
    os.makedirs("img")

for filename, url in covers.items():
    path = f"img/{filename}"
    print(f"Downloading {filename}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx) as response:
            with open(path, 'wb') as f:
                f.write(response.read())
        print(f"Saved {path}")
    except Exception as e:
        print(f"Failed {filename}: {e}")

print("Download sequence complete.")
