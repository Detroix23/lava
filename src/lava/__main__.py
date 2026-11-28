"""
# Lava.
src/lava/__main__.py
"""
from pathlib import Path

from lava import parsing, structures, synthesis


def main() -> None:
    """
    Lava entry-point.
    """
    print("# Lava.")

    p1 = Path("./tests/Degre.md")
    note: structures.Note = parsing.parse(parsing.read_lines(p1))
    print("Note:", note)

    i1 = synthesis.create_index(note)
    print("Index:", i1)

main()
