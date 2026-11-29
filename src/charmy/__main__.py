"""
# Charmap : find UTF8 characters easily. 
"""
import sys
import unicodedata

HELP: str = """
## Usage.

```bash
charmap.py <name>
```
"""

def find(name: str) -> list[tuple[int, str, str]]:
    results: list[tuple[int, str, str]] = []
    for code in range(0x110000):
        try:
            description: str = unicodedata.name(chr(code))
            if (name.upper() in description.upper()):
                results.append((code, chr(code), description))
        except:
            pass

    return results

def main():
    """
    Entry-point.
    """
    print("# Pychar : find characters easily.")
    if len(sys.argv) > 1 and sys.argv[1]: 
        results = find(sys.argv[1])
        if not results:
            print("(!) No results.")
        else:
            print(f"(*) Found {len(results)}:")
            for result in results:
                print(f"> ({result[0]}) {result[2]}")
                print(f"  {result[1]}  ")

    else:
        print("(X) No named passed.")
        
main()
