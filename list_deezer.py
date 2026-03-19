import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = 'https://api.deezer.com/search/album?q=artist:"XXXTentacion"&limit=50'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
res = urllib.request.urlopen(req, context=ctx)
data = json.loads(res.read().decode())

print("Available Albums on Deezer:")
for item in data.get('data', []):
    print(f"ID: {item['id']} | Title: {item['title']} | Cover: {item['cover_xl']}")

