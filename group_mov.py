import re
import json

def group_albums():
    filepath = "albumData.js"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # The file has a structure: const ALBUMS = [ { ... }, { ... } ];
    # But since it's JS, parsing it exactly is tricky in python, so let's extract the JS object by stripping the declaration
    js_code = content.strip()
    # Find the start of the array
    start_idx = js_code.find('[')
    
    # Actually, let's just use string parsing to locate the 3 albums:
    # We will find "mov1", "mov2", "mov3" objects, merge their songs, and delete mov2 and mov3.
    # We'll rename "mov1" to "members-only" and "Members Only Vol. 1-3"
    
    # We can do this with Regex replacement for the objects.
    # Each object:
    #   {
    #     id: "mov1",
    #     name: "Members Only Vol. 1",
    #     year: 2014,
    #     color: "#ef5350",
    #     cover: "img/mov1.jpg",
    #     songs: [ ... ]
    #   },
    
    # Let's extract all songs for each mov version.
    def extract_songs(mov_id):
        pattern = re.compile(r'id:\s*"' + mov_id + r'".*?songs:\s*\[(.*?)\]\n\s*\},', re.DOTALL)
        match = pattern.search(content)
        if match:
            return match.group(1).strip(), match.start(), match.end()
        # if it's the last item, no comma
        pattern2 = re.compile(r'id:\s*"' + mov_id + r'".*?songs:\s*\[(.*?)\]\n\s*\}', re.DOTALL)
        match2 = pattern2.search(content)
        if match2:
            return match2.group(1).strip(), match2.start(), match2.end()
        return None, -1, -1

    songs_mov1, s1, e1 = extract_songs("mov1")
    songs_mov2, s2, e2 = extract_songs("mov2")
    songs_mov3, s3, e3 = extract_songs("mov3")
    
    if not songs_mov1 or not songs_mov2 or not songs_mov3:
        print("Couldn't find all MOV albums.")
        return
        
    all_mov_songs = songs_mov1 + ",\n      " + songs_mov2 + ",\n      " + songs_mov3

    # Now let's remove mov1, mov2, and mov3 completely
    # And insert the unified one where mov1 was
    
    # Remove from end to start to not mess up indexes
    ranges = sorted([(s1, e1), (s2, e2), (s3, e3)], reverse=True)
    
    new_content = content
    for s, e in ranges:
        new_content = new_content[:s] + new_content[e:]
        
    combined_album = f"""{{
    id: "members-only",
    name: "Members Only Vol. 1-3",
    year: "2014-2017",
    color: "#ff5722",
    cover: "img/mov1.jpg",
    songs: [
      {all_mov_songs}
    ]
  }},"""

    # Insert it right after the first album (ice-hotel)
    # ice-hotel ends at the first `  },`
    insert_pos = new_content.find("  },") + 5
    new_content = new_content[:insert_pos] + "\n  " + combined_album + new_content[insert_pos:]
    
    # Fix double commas or trailing commas
    new_content = new_content.replace("},,", "},")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Grouped Members Only Vol 1-3 successfully!")

if __name__ == "__main__":
    group_albums()
