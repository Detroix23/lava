"""
# Lava : lesson synthesis.
src/lava/synthesis.py
"""
from lava.structures import Note, NotePropertyError, Properties

Index = tuple[int, int, int]

def create_index(note: Note) -> Index:
    properties: Properties = note.get_properties()
    checks: list[str] = ["section", "subsection", "index"]
    for check in checks:
        if check not in properties:
            raise NotePropertyError(note, check, "Property missing")
        try:
            int(properties[check])  # type: ignore
        except TypeError as error:
            raise NotePropertyError(note, check, f"Type mismatch (`{error}`)")

    return tuple(properties[check] for check in checks)  # type: ignore

def synthesis(notes: list[Note]) -> Note:
    """
    Aggregate all the `notes` using their headers `properties` :
    - in the lexicographical order of the index 
    `(section, subsection, index)` ;
    - reject the synthesis if any `Note` is missing any of the 
    required properties :
        - `title` ;
        - ...

    Returns: an object `Note`.
    """
    raise NotImplementedError
