import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# Genius or other stable link
url = "https://images.genius.com/023959955369680c8680c4416a241473.1000x1000x1.jpg"
try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    res = urllib.request.urlopen(req, context=ctx)
    with open("img/ice-hotel.jpg", 'wb') as f:
        f.write(res.read())
    print("Success: Ice Hotel")
except Exception as e:
    print(f"Failed: {e}")
