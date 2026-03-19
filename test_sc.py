import urllib.request
import urllib.parse
import json
import ssl
import re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=5) as response:
            return response.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"Error fetching {url}: {e}", flush=True)
        return ""

def get_sc_client_id():
    # Fetch soundcloud.com
    html = fetch("https://soundcloud.com")
    # Find script tags
    scripts = re.findall(r'<script crossorigin src="(https://a-v2\.sndcdn\.com/assets/[^"]+\.js)"></script>', html)
    for script_url in scripts:
        js = fetch(script_url)
        match = re.search(r'client_id:"([^"]+)"', js)
        if match:
            return match.group(1)
    return None

def test_sc_search():
    client_id = get_sc_client_id()
    if not client_id:
        print("Couldn't find client_id")
        return
    print("Found client_id:", client_id)
    query = "XXXTentacion Jocelyn Flores"
    url = f"https://api-v2.soundcloud.com/search/tracks?q={urllib.parse.quote(query)}&client_id={client_id}&limit=1"
    res = fetch(url)
    if res:
        data = json.loads(res)
        if data.get("collection"):
            track = data["collection"][0]
            print("Found track:", track.get("title"))
            print("Track URL:", track.get("permalink_url"))
            print("Track URI:", track.get("uri"))
        else:
            print("No tracks found.")
            
if __name__ == "__main__":
    test_sc_search()
