import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

covers = {
    'ice-hotel': 'https://i.scdn.co/image/ab67616d0000b273806c160566580d6d77c5f1a0',
    'members-only': 'https://i.scdn.co/image/ab67616d0000b273645dcda1b38f1e19b27da917'
}

for name, url in covers.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req, context=ctx)
        with open(f"img/{name}.jpg", 'wb') as f:
            f.write(res.read())
        print(f"Downloaded {name} cover!")
    except Exception as e:
        print(f"Failed {name}: {e}")
