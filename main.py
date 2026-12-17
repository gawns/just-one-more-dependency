"""make.fun "Just One More Dependency" entry: writes one line to /output/entry.txt."""
from pathlib import Path

LINE = (
    "I need just one more dependency: the package I hallucinated last week. "
    "Someone published it since, and all 40,000 of its weekly downloads are me."
)

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
