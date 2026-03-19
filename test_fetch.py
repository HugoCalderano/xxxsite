import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, context=ctx) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return ""

def test():
    # Test LRCLIB API
    lz_url = "https://lrclib.net/api/search?q=" + urllib.parse.quote("XXXTentacion Jocelyn Flores")
    res = fetch(lz_url)
    if res:
        data = json.loads(res)
        if len(data) > 0 and (data[0].get('syncedLyrics') or data[0].get('plainLyrics')):
            print("LRCLIB Success")
        else:
            print("LRCLIB No Lyrics")
            
    # Test YouTube
    yt_url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote("XXXTentacion Jocelyn Flores audio")
    yt_res = fetch(yt_url)
    import re
    match = re.search(r'"videoId":"(.*?)"', yt_res)
    if match:
        print("YT Success:", match.group(1))
    else:
        print("YT Failed")

if __name__ == "__main__":
    test()
