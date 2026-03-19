import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = {
    'img/ice-hotel.jpg': 'https://i.ytimg.com/vi/kYJmR5E3-V4/hqdefault.jpg',
    'img/members-only.jpg': 'https://i.ytimg.com/vi/_W_l3wJ0-O8/hqdefault.jpg'
}

for path, url in urls.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req, context=ctx)
        with open(path, 'wb') as f:
            f.write(res.read())
        print(f"Downloaded {path} from YouTube.")
    except Exception as e:
        print(f"Failed {path}: {e}")
