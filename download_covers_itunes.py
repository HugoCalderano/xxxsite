import urllib.request
import urllib.parse
import json
import re
import os
import ssl
import time

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=10) as response:
            return response.read()
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def get_itunes_cover(album_name):
    query = f"XXXTentacion {album_name}"
    url = f"https://itunes.apple.com/search?term={urllib.parse.quote(query)}&entity=album&limit=1"
    res = fetch(url)
    if res:
        try:
            data = json.loads(res.decode('utf-8'))
            if data["resultCount"] > 0:
                img_url = data["results"][0]["artworkUrl100"]
                # Get high res
                return img_url.replace("100x100bb", "600x600bb")
        except Exception as e:
            print("JSON parse error:", e)
    return None

def main():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    pattern = re.compile(r'id:\s*"([^"]+)",\s*name:\s*"([^"]+)",.*?cover:\s*"([^"]+)"', re.DOTALL)
    matches = list(pattern.finditer(content))
    new_content = content
    
    if not os.path.exists("img"):
        os.makedirs("img")

    for match in matches:
        album_id = match.group(1)
        album_name = match.group(2)
        old_cover = match.group(3)
        
        if old_cover.startswith("img/"):
            continue
            
        print(f"Searching iTunes for '{album_name}'...")
        cover_url = get_itunes_cover(album_name)
        
        # Fallbacks for specific EPs/Mixtapes not on iTunes
        if not cover_url:
            if album_id == "ice-hotel":
                cover_url = "https://i1.sndcdn.com/artworks-000109590812-78d1z1-t500x500.jpg"
            elif album_id == "mov1":
                cover_url = "https://i1.sndcdn.com/artworks-000114003006-lystst-t500x500.jpg"
            elif album_id == "mov2":
                cover_url = "https://i1.sndcdn.com/artworks-000133880572-w76c9y-t500x500.jpg"
            elif album_id == "mov3":
                cover_url = "https://i1.sndcdn.com/artworks-000236058091-q0f0i0-t500x500.jpg"
            else:
                cover_url = old_cover
                
        if cover_url:
            local_path = f"img/{album_id}.jpg"
            print(f"Downloading {cover_url} to {local_path}...")
            img_data = fetch(cover_url)
            if img_data:
                with open(local_path, 'wb') as f_img:
                    f_img.write(img_data)
                
                # Replace exactly the old_cover block
                new_content = new_content.replace(f'cover: "{old_cover}"', f'cover: "{local_path}"')
            else:
                print(f"Failed to download image data for {album_name}")
        
        time.sleep(1)
            
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Done downloading covers via iTunes/SoundCloud!")

if __name__ == "__main__":
    main()
