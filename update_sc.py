import urllib.request
import urllib.parse
import json
import ssl
import re
import time

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=5) as response:
            return response.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return ""

def get_sc_client_id():
    html = fetch("https://soundcloud.com")
    scripts = re.findall(r'<script crossorigin src="(https://a-v2\.sndcdn\.com/assets/[^"]+\.js)"></script>', html)
    for script_url in scripts:
        js = fetch(script_url)
        match = re.search(r'client_id:"([^"]+)"', js)
        if match:
            return match.group(1)
    return None

CLIENT_ID = get_sc_client_id()

def get_sc_uri(query):
    if not CLIENT_ID: return ""
    url = f"https://api-v2.soundcloud.com/search/tracks?q={urllib.parse.quote(query)}&client_id={CLIENT_ID}&limit=1"
    res = fetch(url)
    if res:
        try:
            data = json.loads(res)
            if data.get("collection") and len(data["collection"]) > 0:
                uri = data["collection"][0].get("uri")
                if uri:
                    return uri
        except:
            pass
    return ""

def main():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern should match title, duration, youtubeId, lyrics
    song_pattern = re.compile(r'\{\s*title:\s*"([^"]+)",\s*duration:\s*"([^"]+)",\s*(?:youtubeId:\s*"([^"]+)",\s*)?lyrics:\s*"(.*?)"\s*\}', re.DOTALL)
    
    matches = list(song_pattern.finditer(content))
    new_content = ""
    last_end = 0
    curr = 0
    total = len(matches)
    
    for match in matches:
        curr += 1
        title = match.group(1)
        duration = match.group(2)
        old_lyrics = match.group(4)
        
        new_content += content[last_end:match.start()]
        
        sc_uri = get_sc_uri("XXXTentacion " + title)
        
        lyrics_clean = old_lyrics.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\r', '')
        
        res_str = f'{{ title: "{title}", duration: "{duration}", soundcloudUri: "{sc_uri}", lyrics: "{lyrics_clean}" }}'
        new_content += res_str
        
        last_end = match.end()
        print(f"[{curr}/{total}] Processed: {title} | SC: {sc_uri}", flush=True)
        time.sleep(0.1)
        
    new_content += content[last_end:]
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Done! albumData.js updated.", flush=True)

if __name__ == "__main__":
    main()
