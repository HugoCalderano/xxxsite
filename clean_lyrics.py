import re

def clean_lyrics():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # We need to find all the lyrics values inside albumData.js
    # pattern: lyrics: "..."
    # Warning: they might contain escaped quotes \"
    
    # Let's find each song object block
    # Instead of full regex, let's just find `lyrics: "` and the closing `"`
    
    # Actually, we can just replace the specific garbage:
    # Garbage starts with digits + " Contributors" optionally followed by "Translations" and language names
    # until a newline or end of the string.
    # Note: in JS, escaped newlines are "\\n"
    
    def replacer(match):
        lyrics = match.group(1)
        
        # Remove patterns like `197 ContributorsTranslationsPolskiFrançaisTürkçe\n\n\n\n`
        # Because we're in a JS string, newline is `\n` literal
        
        # Regular expression for:
        # Any number of digits + " Contributors" + anything until the first "\\n\\n" or "\\n[" or end of string.
        # But wait, we can just do:
        lyrics = re.sub(r'^\d+\s*Contributors.*?(\\n\\n|\\n\[)', r'\1', lyrics, count=1)
        
        # If it's just "144 ContributorsTranslations..." with no actual lyrics (no \n)
        lyrics = re.sub(r'^\d+\s*Contributors[^\\]*$', '', lyrics)
        
        # Also let's clean up `[Verse 2]`, it's not strictly garbage but maybe user wants it? User said "bazilarinin basinda diller yer alan kisimlar var" (languages at the beginning).
        
        # There's also "burda listelenicek soz bulunamadi" and others.
        lyrics = lyrics.strip()
        
        if not lyrics:
            lyrics = "burda listelenicek soz bulunamadi"
            
        return f'lyrics: "{lyrics}"'

    # Match lyrics: "..." avoiding matching the end of the line too early
    # Since lyrics can have \", we use a non-greedy .*? and check that we end at `" }` or similar
    # Actually `lyrics: "(.*?)"\s*\}` is what it looks like.
    
    new_content = re.sub(r'lyrics:\s*"(.*?)"', replacer, content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Lyrics cleaned up!")

if __name__ == "__main__":
    clean_lyrics()
