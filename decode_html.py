import re
import html

def decode_html():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    def replacer(match):
        lyrics = match.group(1)
        lyrics = html.unescape(lyrics)
        return f'lyrics: "{lyrics}"'
    
    new_content = re.sub(r'lyrics:\s*"(.*?)"', replacer, content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Decoded HTML entities in lyrics!")

if __name__ == "__main__":
    decode_html()
