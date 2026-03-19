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
        with urllib.request.urlopen(req, context=ctx) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return ""

def test_genius():
    query = "XXXTentacion Jocelyn Flores"
    url = f"https://genius.com/api/search/multi?q={urllib.parse.quote(query)}"
    res = fetch(url)
    if res:
        data = json.loads(res)
        sections = data.get('response', {}).get('sections', [])
        song_url = None
        for sec in sections:
            if sec.get('type') == 'song':
                hits = sec.get('hits', [])
                if hits:
                    song_url = hits[0].get('result', {}).get('url')
                    break
        if song_url:
            print("Genius Found URL:", song_url)
            html = fetch(song_url)
            # Find Lyrics div. Beautiful Soup is better but we can regex
            lyrics_matches = re.findall(r'data-lyrics-container="true".*?>(.*?)</div>', html, re.DOTALL)
            if lyrics_matches:
                lyrics = ""
                for match in lyrics_matches:
                    clean = re.sub(r'<br/?>', '\n', match)
                    clean = re.sub(r'<.*?>', '', clean)
                    lyrics += clean + "\n"
                print("Genius Lyrics snippet:", lyrics[:100].replace('\n', ' '))
            else:
                print("Genius Lyrics container not found in HTML")
        else:
            print("Genius Song URL not found")

if __name__ == "__main__":
    test_genius()
