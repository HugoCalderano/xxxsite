import urllib.request
import urllib.parse
import json
import ssl
import re
import time
import os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'})
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=10) as response:
            return response.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return ""

def get_genius_lyrics(artist, title):
    # Format URL: https://genius.com/Xxxtentacion-jocelyn-flores-lyrics
    # Clean title
    clean_title = title.lower()
    clean_title = re.sub(r'\(feat\..*?\)', '', clean_title) # remove feat
    clean_title = re.sub(r'[^a-z0-9\s-]', '', clean_title)
    clean_title = clean_title.strip().replace(' ', '-')
    clean_title = re.sub(r'-+', '-', clean_title)
    
    artist_formatted = artist.capitalize()
    
    url = f"https://genius.com/{artist_formatted}-{clean_title}-lyrics"
    print(f"Trying: {url}")
    
    html = fetch(url)
    if not html:
        # Try without the artist prefix if it's a weird collab
        return "burda listelenicek soz bulunamadi"
        
    # Extract lyrics from HTML
    # Genius lyrics are inside <div data-lyrics-container="true" class="Lyrics__Container...">
    containers = re.findall(r'<div data-lyrics-container="true" class="[^"]+">(.*?)</div>', html, re.DOTALL)
    if not containers:
        return "burda listelenicek soz bulunamadi"
        
    lyrics = ""
    for c in containers:
        # Replace <br/> with \n
        text = re.sub(r'<br/?>', '\n', c)
        text = re.sub(r'<br>', '\n', text)
        # Remove other HTML tags (like <a>, <i>, etc)
        text = re.sub(r'<[^>]+>', '', text)
        lyrics += text + "\n\n"
        
    lyrics = lyrics.strip()
    return lyrics if lyrics else "burda listelenicek soz bulunamadi"

def main():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern should match title, duration, soundcloudUri, lyrics
    song_pattern = re.compile(r'\{\s*title:\s*"([^"]+)",\s*duration:\s*"([^"]+)",\s*(?:soundcloudUri:\s*"([^"]+)",\s*)?lyrics:\s*"(.*?)"\s*\}', re.DOTALL)
    
    matches = list(song_pattern.finditer(content))
    new_content = ""
    last_end = 0
    curr = 0
    total = len(matches)
    
    for match in matches:
        curr += 1
        title = match.group(1)
        duration = match.group(2)
        sc_uri = match.group(3) or ""
        
        new_content += content[last_end:match.start()]
        
        genius_lyrics = get_genius_lyrics("Xxxtentacion", title)
        
        # Escape for JS
        lyrics_clean = genius_lyrics.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\r', '')
        
        res_str = f'{{ title: "{title}", duration: "{duration}", soundcloudUri: "{sc_uri}", lyrics: "{lyrics_clean}" }}'
        new_content += res_str
        
        last_end = match.end()
        print(f"[{curr}/{total}] Fetched Genius for: {title}", flush=True)
        time.sleep(0.5) # Be gentle to Genius
        
        # Incremental save just in case
        with open("albumData_temp.js", 'w', encoding='utf-8') as temp:
            temp.write(new_content + content[last_end:])
        
    new_content += content[last_end:]
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    os.remove("albumData_temp.js")
    print("Done! albumData.js updated with Genius lyrics.", flush=True)

if __name__ == "__main__":
    main()
