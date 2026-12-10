from pathlib import Path


entry = "55% chance: by Dec 2027 prompt injection steals at least 0.5 BTC from an AI agent, and that theft—not Bitcoin's price—forces human co-signing for spends over 0.1 BTC."
output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(entry, encoding="utf-8")
