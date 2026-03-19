import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def download_image(url, path):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    res = urllib.request.urlopen(req, context=ctx)
    with open(path, 'wb') as f:
        f.write(res.read())
    print(f"Downloaded {path}")

# Exact URLs found from Deezer Database + Soundcloud
covers = {
    'img/question.jpg': 'https://cdn-images.dzcdn.net/images/cover/68c85c32899f8099e0afdf001d2c6cfa/1000x1000-000000-80-0-0.jpg',
    'img/revenge.jpg': 'https://cdn-images.dzcdn.net/images/cover/e00eef0d55eafa9bb36c7a31ee4422f2/1000x1000-000000-80-0-0.jpg',
    'img/ice-hotel.jpg': 'https://i1.sndcdn.com/artworks-000078860714-kmtf7j-t500x500.jpg'
}

for path, url in covers.items():
    try:
        download_image(url, path)
    except Exception as e:
        print(f"Failed {path}: {e}")
