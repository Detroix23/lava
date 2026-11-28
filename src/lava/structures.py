"""
# Lava : structures.
src/lava/structures.py
"""
from typing import Final

Properties = dict[str, object]

class Note:
    """
    # Obsidian `Note`.
    """
    _properties: Properties
    _body: str

    def __init__(
        self,
        properties: Properties,
        body: str
    ) -> None:
        self._properties = properties
        self._body = body

        return

    def __repr__(self) -> str:
        return f"Note(properties={self.get_properties()}, body=\"{self.get_body()}\")"

    def get_properties(self) -> Properties:
        return self._properties

    def get_body(self) -> str:
        return self._body

NOTE_EMPTY: Final[Note] = Note({}, "")
