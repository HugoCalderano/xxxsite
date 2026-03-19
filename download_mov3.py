import urllib.request
import ssl
import os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

headers = {'User-Agent': 'Mozilla/5.0'}

url = "https://is1-ssl.mzstatic.com/image/thumb/Music115/v4/78/c7/bb/78c7bb24-e0c5-6174-8731-120e6491bcf8/888915420768_cover.jpg/1200x1200bb.jpg"
filename = "img/members-only.jpg"

if not os.path.exists("img"):
    os.makedirs("img")

print(f"Downloading {filename}...")
try:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, context=ctx) as response:
        with open(filename, 'wb') as f:
            f.write(response.read())
    print(f"Saved {filename}")
except Exception as e:
    print(f"Failed: {e}")
