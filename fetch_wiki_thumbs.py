import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def download(url, path):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    res = urllib.request.urlopen(req, context=ctx)
    with open(path, 'wb') as f:
        f.write(res.read())
    print(f"Downloaded {path}")

covers = {
    'img/ice-hotel.jpg': 'https://upload.wikimedia.org/wikipedia/en/thumb/2/23/XXXTentacion_-_Ice_Hotel.png/500px-XXXTentacion_-_Ice_Hotel.png',
    'img/members-only.jpg': 'https://upload.wikimedia.org/wikipedia/en/thumb/9/91/Members_Only_Vol.1_cover.jpg/500px-Members_Only_Vol.1_cover.jpg'
}

for path, url in covers.items():
    try:
        download(url, path)
    except Exception as e:
        print(f"Failed {path}: {url} -> {e}")
