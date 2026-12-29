"""Find the header row of an Excel sheet without any service. Free, runs on your machine.

    python examples/find_header.py report.xlsx
"""
import sys
from collections import Counter

from openpyxl import load_workbook


def find_header(rows, look=50):
    """Index of the row that names the columns, or None.

    That row is about as wide as the table and holds only text. Notes above the
    table can look the same, so the widest such row among the next few wins.
    """
    filled = [[c for c in row if c not in (None, "")] for row in rows[:look]]
    widths = Counter(len(cells) for cells in filled if len(cells) > 1)
    if not widths:
        return None
    enough = max(2, widths.most_common(1)[0][0] * 0.7)
    found = [i for i, cells in enumerate(filled)
             if len(cells) >= enough and all(isinstance(c, str) for c in cells)]
    if not found:
        return None
    near = [i for i in found if i < found[0] + 5]
    return max(near, key=lambda i: len(filled[i]))


def records(rows):
    """The rows under the header as dictionaries, up to the first empty row."""
    top = find_header(rows)
    if top is None:
        return []
    names, out = rows[top], []
    for row in rows[top + 1:]:
        if all(c in (None, "") for c in row):
            break
        out.append({n: c for n, c in zip(names, row) if n not in (None, "")})
    return out


if __name__ == "__main__":
    book = load_workbook(sys.argv[1], read_only=True, data_only=True)
    for sheet in book:
        rows = [list(r) for r in sheet.iter_rows(values_only=True)]
        top = find_header(rows)
        if top is None:
            print(f"{sheet.title}: no header found")
            continue
        found = records(rows)
        print(f"{sheet.title}: header in row {top + 1}, {len(found)} rows")
        print("  first row:", found[0] if found else None)
