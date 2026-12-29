"""Excel, ODS or CSV to JSON, wherever the table starts on the sheet.

    python examples/excel_to_json.py https://example.com/report.xlsx rows.json
"""
import json
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient

SAMPLE = "https://raw.githubusercontent.com/tidyverse/readxl/main/inst/extdata/deaths.xlsx"
url = sys.argv[1] if len(sys.argv) > 1 else SAMPLE
target = sys.argv[2] if len(sys.argv) > 2 else "rows.json"

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("fileorchard/spreadsheet-to-json").call(
    run_input={"files": [url], "keyStyle": "snake_case"},
    max_total_charge_usd=Decimal("0.10"),  # the run stops before it costs more
)

rows = list(client.dataset(run.default_dataset_id).iterate_items())
with open(target, "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)
print(f"{len(rows)} rows saved to {target}")

# The report says which row was used as the header, sheet by sheet.
report = client.key_value_store(run.default_key_value_store_id).get_record("OUTPUT")
print(json.dumps(report["value"], ensure_ascii=False, indent=2))
