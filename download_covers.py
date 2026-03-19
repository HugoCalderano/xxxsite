import urllib.request
import re
import os
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def main():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find id and cover
    # format: id: "ice-hotel", ... cover: "https://..."
    pattern = re.compile(r'id:\s*"([^"]+)",.*?cover:\s*"([^"]+)"', re.DOTALL)
    
    matches = list(pattern.finditer(content))
    new_content = content
    
    if not os.path.exists("img"):
        os.makedirs("img")

    for match in matches:
        album_id = match.group(1)
        cover_url = match.group(2)
        
        if cover_url.startswith("img/"):
            continue # already local
            
        local_path = f"img/{album_id}.jpg"
        
        print(f"Downloading {cover_url} to {local_path}...")
        req = urllib.request.Request(cover_url, headers={'User-Agent': 'Mozilla/5.0'})
        try:
            with urllib.request.urlopen(req, context=ctx, timeout=10) as response:
                with open(local_path, 'wb') as f_img:
                    f_img.write(response.read())
            
            # Replace in content
            new_content = new_content.replace(f'cover: "{cover_url}"', f'cover: "{local_path}"')
        except Exception as e:
            print(f"Failed to download {album_id}: {e}")
            
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Done downloading covers!")

if __name__ == "__main__":
    main()
