"""
# Lava : lesson synthesis.
src/lava/synthesis.py
"""
from typing import Final

from lava.structures import Note, NotePropertyError, Properties

Index = tuple[int, int, int]
INDEX_PROPERTIES: Final[list[str]] = ["section", "subsection", "index"]

def check_index_property(
    note: Note, 
    properties: Properties, 
    property: str,
) -> None | Exception:
    """
    Test a given `property` and returns :
    - `None` if everything is correct ;
    - an `Exception` else. 
    """
    if property not in properties:
        return NotePropertyError(note, property, "Property missing")
    try:
        int(properties[property])  # type: ignore
    except TypeError as error:
        return NotePropertyError(
            note, property, f"Type mismatch (`{error}`)"
        )
    return

def create_index(note: Note) -> Index:
    """
    Create the `Index` used to sort `Note`s.

    Errors :
    - raise according to `check_index_property`.
    """
    properties: Properties = note.get_properties()
    
    for property in INDEX_PROPERTIES:
        if report := check_index_property(note, properties, property):
            raise report

    return tuple(properties[check] for check in INDEX_PROPERTIES)  # type: ignore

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
