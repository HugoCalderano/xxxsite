"""
Legacy entrypoint kept for compatibility.
New behavior: safe candidate generation (no direct overwrite).
"""

from tools.generate_candidates import main

if __name__ == "__main__":
    main()
