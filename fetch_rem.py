import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

covers = {
    'question': 'https://i.scdn.co/image/ab67616d0000b2730b207e78438db1a38a9d18b3',
    'revenge': 'https://i.scdn.co/image/ab67616d0000b273b4001b6af53c30620ed1a34b',
    'ice-hotel': 'https://i1.sndcdn.com/artworks-000078860714-kmtf7j-t500x500.jpg',
    'members-only': 'https://i.scdn.co/image/ab67616d0000b273645dcda1b38f1e19b27da917'
}

for _id, url in covers.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx) as res:
            with open(f"img/{_id}.jpg", 'wb') as f:
                f.write(res.read())
        print(f"Downloaded {_id}")
    except Exception as e:
        print(f"Failed {_id}: {e}")
