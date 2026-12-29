"""Audio, video or a podcast feed to SRT subtitles.

    python examples/audio_to_srt.py https://example.com/interview.mp4
"""
import os
import sys
from decimal import Decimal
from pathlib import Path

from apify_client import ApifyClient

SAMPLE = "https://raw.githubusercontent.com/librosa/data/main/audio/5703-47212-0000.ogg"
url = sys.argv[1] if len(sys.argv) > 1 else SAMPLE

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("fileorchard/transcribe-audio-video").call(
    run_input={"media": [url]},
    max_total_charge_usd=Decimal("1.00"),  # the run stops before it costs more
)
store = client.key_value_store(run.default_key_value_store_id)

for item in client.dataset(run.default_dataset_id).iterate_items():
    if item["status"] == "failed":
        print("Failed:", item["error"])
        continue
    key = item["srtUrl"].split("/")[-1].split("?")[0]
    target = Path(item["file"]).stem + ".srt"
    Path(target).write_bytes(store.get_record_as_bytes(key)["value"])
    print(f"{target}: {item['language']}, {item['words']} words, {item['minutes']} min")
