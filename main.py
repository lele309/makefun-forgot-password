from pathlib import Path

login_excuse_line = "I made it unforgettable after the last lockout, wrote the hint on a sticky note, then stuck it to the kettle I gave away."
login_excuse_path = Path("/output/entry.txt")
login_excuse_path.parent.mkdir(parents=True, exist_ok=True)
login_excuse_path.write_text(login_excuse_line.strip())
