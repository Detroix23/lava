"""
# Lava : structures.
src/lava/structures.py
"""
from collections.abc import Callable
from typing import Final, TypeVar

TRY_EXCEPT_TYPE = TypeVar("TRY_EXCEPT_TYPE")
def try_except[TRY_EXCEPT_TYPE](
    success: Callable[[], TRY_EXCEPT_TYPE],
    failure: Callable[[Exception], TRY_EXCEPT_TYPE],
    exceptions: tuple[type[
        Exception 
        | BaseException 
    ], ...],
) -> TRY_EXCEPT_TYPE:
    """
    Expressive `try-except`.
    """
    try:
        return success()
    except exceptions as received:
        return failure(received)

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

    def __repr__(self) -> str:
        return (
            f"Note(properties={self.get_properties()}, "
            f"body=\"{self.get_body()}\")"
        )

    def get_properties(self) -> Properties:
        return self._properties

    def get_body(self) -> str:
        return self._body

NOTE_EMPTY: Final[Note] = Note({}, "")


class NotePropertyError(Exception):
    note: Note
    property: str
    message: str

    def __init__(self, note: Note, property: str, message: str = "") -> None:
        super().__init__(message)
        self.note = note
        self.property = property
        self.message = message

    def __str__(self) -> str:
        return f"""
(X) NotePropertyError : 
note=```
{self.note}
```
property=`{self.property}`
message={self.message}
"""

    def __repr__(self) -> str:
        return f"""
(X) NotePropertyError : 
note={self.note}
property={self.property}
message={self.message}.
"""
