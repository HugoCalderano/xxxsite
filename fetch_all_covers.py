import urllib.request
import ssl
import os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def download(url, path):
    print(f"Downloading {url} to {path}...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    res = urllib.request.urlopen(req, context=ctx)
    with open(path, 'wb') as f:
        f.write(res.read())

covers = {
    'img/ice-hotel.jpg': 'https://i1.sndcdn.com/artworks-000078860714-kmtf7j-t500x500.jpg',
    'img/members-only.jpg': 'https://cdn-images.dzcdn.net/images/cover/5df346557e4e71b261adb2dc090f2ad0/1000x1000-000000-80-0-0.jpg',
    'img/revenge.jpg': 'https://cdn-images.dzcdn.net/images/cover/e00eef0d55eafa9bb36c7a31ee4422f2/1000x1000-000000-80-0-0.jpg',
    'img/17.jpg': 'https://cdn-images.dzcdn.net/images/cover/b7d770d1049a3d4742d5ac0759b501e9/1000x1000-000000-80-0-0.jpg',
    'img/question.jpg': 'https://cdn-images.dzcdn.net/images/cover/68c85c32899f8099e0afdf001d2c6cfa/1000x1000-000000-80-0-0.jpg',
    'img/skins.jpg': 'https://cdn-images.dzcdn.net/images/cover/31826748d576ae33bc22632f7a95ac4f/1000x1000-000000-80-0-0.jpg',
    'img/bvf.jpg': 'https://cdn-images.dzcdn.net/images/cover/cec40f144f8dda85a284559d1d052b30/1000x1000-000000-80-0-0.jpg'
}

if not os.path.exists('img'):
    os.makedirs('img')

for path, url in covers.items():
    try:
        download(url, path)
    except Exception as e:
        print(f"Failed {path}: {e}")
