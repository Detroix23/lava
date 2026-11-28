"""
# Lava : parsing Obsidian notes.
src/lava/parsing.py
"""
import pathlib
from typing import Final

import yaml
from yaml import scanner

from lava.structures import NOTE_EMPTY, Note, Properties, try_except

PROPERTIES_SEPARATOR: Final[str] = "---"

def read_lines(path: pathlib.Path) -> list[str]:
    """
    Reads `path` and returns the lines of the file as a `list[str]`.
    """
    return open(path).read().split("\n")

def find_properties_separator(start: int, data: list[str]) -> int:
    """
    Returns:
    - the index of the first `PROPERTIES_SEPARATOR` found after `start`;
    - `len(data)` if not found.
    """
    return (
        start
        if start >= len(data) or data[start] == PROPERTIES_SEPARATOR
        else find_properties_separator(start + 1, data)  
    )

def index_properties(data: list[str]) -> int:
    """
    Returns :
    - the index of the end of properties ;
    - `0` if `data` has no properties ;
    - `len(data)` if properties is not well circumvented.
    """
    return (
        find_properties_separator(1, data)
        if data[0] == PROPERTIES_SEPARATOR
        else 0
    )

def yaml_safer_load(
    data: list[str], 
    start: int, 
    end: int | None = None
) -> Properties:
    return try_except(
        success=lambda: yaml.safe_load("\n".join(
            data[start:end if end is not None else len(data)]
        )),
        failure=lambda failure: {"parsing_failed": str(failure)},
        exceptions=(scanner.ScannerError,)
    )
    #return yaml.safe_load("\n".join(data[start:end]))

def parse(data: list[str]) -> Note:
    """
    Parse the raw string data of a note to extract :
    - top file formatted YAML `properties` ;
    - note `body` ;
    """
    middle: int = index_properties(data)
    return (
        NOTE_EMPTY
        if middle in {0, 1, len(data)}
        else Note(
            properties=yaml_safer_load(data, middle + 1),
            body="\n".join(data[middle + 1:]),
        )
    )
