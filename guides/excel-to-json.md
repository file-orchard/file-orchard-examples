# Excel to JSON in Python when the table does not start in row 1

Most Excel to JSON examples assume that the first row holds the column names. Many real files open with a title, a few notes and a blank row instead. This guide shows what goes wrong, a free script that finds the right row, and when a paid tool saves you time.

## What goes wrong

The readxl project keeps a good test file, [deaths.xlsx](https://raw.githubusercontent.com/tidyverse/readxl/main/inst/extdata/deaths.xlsx). It has four lines of notes above the table and a few more below it. Read it with the pandas defaults:

```python
import pandas as pd

df = pd.read_excel("deaths.xlsx")
print(list(df.columns))
# ['Lots of people', 'Unnamed: 1', 'Unnamed: 2', 'Unnamed: 3', 'Unnamed: 4', 'Unnamed: 5']
```

If you know where the header is, say so. pandas counts from 0, so row 5 is `header=4`:

```python
df = pd.read_excel("deaths.xlsx", header=4, nrows=10)
df.to_json("rows.json", orient="records", date_format="iso")
```

Keep `date_format="iso"`. Without it, pandas 3.1 still writes dates as numbers such as `-725241600000`.

CSV files have a trap of their own: codes lose their zeros. `pd.read_csv` turns `00123` into `123`, unless you name the column as text with `dtype={"id": str}`.

## Free: let a script find the header

You rarely know the row in advance when files come from different people. [find_header.py](../examples/find_header.py) looks for the first row that is about as wide as the table and holds only text:

```bash
python examples/find_header.py deaths.xlsx
# arts: header in row 5, 14 rows
```

We compared it with our own converter on 99 sheets from 65 public workbooks. Both chose the same row on 83 of them. Where the header was not in row 1, they agreed on 27 of 29.

It gives up on lists with a single column and on tables whose column names are numbers or dates. It reads only XLSX files.

## Paid: any spreadsheet, one call

[Spreadsheet to JSON](https://apify.com/fileorchard/spreadsheet-to-json) also reads XLS, XLSB, ODS, CSV and TSV, finds the separator and the encoding, and keeps codes such as `00123` as text. This is the core of [excel_to_json.py](../examples/excel_to_json.py):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("fileorchard/spreadsheet-to-json").call(
    run_input={
        "files": ["https://raw.githubusercontent.com/tidyverse/readxl/main/inst/extdata/deaths.xlsx"],
        "keyStyle": "snake_case",
    }
)
rows = list(client.dataset(run.default_dataset_id).iterate_items())
print(rows[0])
```

```json
{"_file": "deaths.xlsx", "_sheet": "arts", "_row": 6, "name": "David Bowie", "profession": "musician", "age": 69, "has_kids": true, "date_of_birth": "1947-01-08", "date_of_death": "2016-01-10"}
```

Every row says which file, sheet and row it came from, so you can check it at the source.

Notes written under a table come back as rows, because nothing separates them from data for sure. In this file they fill only one or two of the six columns, so they are easy to drop:

```python
def filled(row):
    return sum(v is not None for k, v in row.items() if not k.startswith("_"))

rows = [r for r in rows if filled(r) > 2]
print(len(rows))  # 20
```

This file costs $0.02 on the free Apify plan. Files that cannot be read cost nothing.

## Which one to use

- **The layout never changes:** pandas with `header=`.
- **A few messy XLSX files:** `find_header.py`.
- **Many files from many people, old formats, or CSV files from several countries:** the paid tool.

---

*File Orchard makes Spreadsheet to JSON. This guide was written with the help of AI, and its code was run on the file shown.*
