import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = "https://coverartarchive.org/release/c97f2597-ed0a-471a-96d5-a7b632616a2d/7542171408-1200.jpg"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
res = urllib.request.urlopen(req, context=ctx)
with open("img/ice-hotel.jpg", 'wb') as f:
    f.write(res.read())
print("Downloaded Ice Hotel cover!")
