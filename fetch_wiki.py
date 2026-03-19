import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch_wiki_image(title, filename):
    url = f"https://en.wikipedia.org/w/api.php?action=query&titles={urllib.parse.quote(title)}&prop=pageimages&format=json&pithumbsize=1000"
    req = urllib.request.Request(url, headers={'User-Agent': 'MyXXXTentacionApp/1.0'})
    res = urllib.request.urlopen(req, context=ctx)
    data = json.loads(res.read().decode())
    
    pages = data['query']['pages']
    for page_id, page_info in pages.items():
        if 'thumbnail' in page_info:
            img_url = page_info['thumbnail']['source']
            print(f"Found {title}: {img_url}")
            
            img_req = urllib.request.Request(img_url, headers={'User-Agent': 'MyXXXTentacionApp/1.0'})
            img_res = urllib.request.urlopen(img_req, context=ctx)
            with open(filename, 'wb') as f:
                f.write(img_res.read())
            print(f"Saved {filename}")
            return
    print(f"No image found for {title}")

import urllib.parse
fetch_wiki_image("Ice Hotel (EP)", "img/ice-hotel.jpg")
fetch_wiki_image("Members Only, Vol. 1", "img/members-only.jpg")
