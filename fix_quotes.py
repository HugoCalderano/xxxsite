import re

def fix_quotes():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the content between lyrics: " and " }
    # Since there could be unescaped quotes inside, we match up to " } or " \n }
    pattern = re.compile(r'lyrics:\s*"(.*?)"(?=\s*\})', re.DOTALL)
    
    def replacer(match):
        lyrics = match.group(1)
        # Fix double quotes inside lyrics
        # First remove existing escapes to avoid double-escaping
        lyrics = lyrics.replace('\\"', '"')
        # Escape all double quotes
        lyrics = lyrics.replace('"', '\\"')
        return f'lyrics: "{lyrics}"'

    new_content = pattern.sub(replacer, content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Fixed unescaped quotes in lyrics!")

if __name__ == "__main__":
    fix_quotes()
