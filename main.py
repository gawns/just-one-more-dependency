"""Entry for make.fun's "Just One More Dependency": prints the excuse to /output/entry.txt."""
import os

EXCUSE = (
    "I only need one more dependency to remove the other 340 dependencies; "
    "it's 2 kilobytes, it has no dependencies, and it installs 341."
)

target_dir = os.path.join(os.sep, "output")
os.makedirs(target_dir, exist_ok=True)
with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(EXCUSE + "\n")
