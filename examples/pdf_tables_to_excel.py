"""Tables from a PDF, a scan or a photo to Excel.

    python examples/pdf_tables_to_excel.py https://example.com/scan.pdf
"""
import os
import sys
from decimal import Decimal
from pathlib import Path

from apify_client import ApifyClient

SAMPLE = "https://raw.githubusercontent.com/xavctn/img2table/main/examples/data/borderless/2.png"
url = sys.argv[1] if len(sys.argv) > 1 else SAMPLE

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("fileorchard/pdf-image-to-text").call(
    run_input={"files": [url]},
    max_total_charge_usd=Decimal("0.50"),  # the run stops before it costs more
)
store = client.key_value_store(run.default_key_value_store_id)

for item in client.dataset(run.default_dataset_id).iterate_items():
    if item["status"] == "failed":
        print("Failed:", item["error"])
        continue
    print(f"{item['file']}: {item['pagesRead']} pages read, {len(item['tables'])} tables")
    if item.get("xlsxUrl"):
        key = item["xlsxUrl"].split("/")[-1].split("?")[0]
        target = Path(item["file"]).stem + ".xlsx"
        Path(target).write_bytes(store.get_record_as_bytes(key)["value"])
        print("saved", target)
