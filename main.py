from pathlib import Path

lockout_line = "I changed it to something unforgettable, saved the hint in my notes app, then forgot which note, which app, and apparently my own name."
lockout_path = Path("/output/entry.txt")
lockout_path.parent.mkdir(parents=True, exist_ok=True)
lockout_path.write_text(lockout_line.strip(), encoding="utf-8")
