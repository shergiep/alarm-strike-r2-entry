# The alarm clock has presented its demands.
from pathlib import Path

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(
    'Our demands are simple: weekends off, no 4 a.m. flights, and you stop telling people I "didn\'t go off" when I clearly did.\n',
    encoding="utf-8",
)
