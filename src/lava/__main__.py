"""
# Lava.
src/lava/__main__.py
"""
from pathlib import Path

from lava import structures, parsing

def main() -> None:
    """
    Lava entry-point.
    """
    print("# Lava.")

    note: structures.Note = parsing.parse(parsing.read_lines(Path("./tests/Degre.md")))

    print(note)

    return

main()
