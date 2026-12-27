from pathlib import Path

password_excuse = "I changed it after locking myself out in my pajamas, then proudly forgot the new one before the kettle boiled."
entry_path = Path("/output/entry.txt")
entry_path.parent.mkdir(parents=True, exist_ok=True)
entry_path.write_text(password_excuse.strip())
