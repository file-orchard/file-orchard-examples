# File Orchard examples

Small, tested Python scripts for files that refuse to be simple: spreadsheets with notes above the table, recordings that need subtitles, and PDFs that turn out to be scans.

Three scripts are free and run on your machine. Three call our paid tools on [Apify](https://apify.com/fileorchard), for files the free ones cannot handle. Each guide says when the free script is enough.

| You have | Free, on your machine | With an Apify tool | Guide |
| --- | --- | --- | --- |
| An Excel file whose table does not start in row 1 | [find_header.py](examples/find_header.py) | [excel_to_json.py](examples/excel_to_json.py) | [Excel to JSON](guides/excel-to-json.md) |
| Subtitles to check, or a recording without any | [check_srt.py](examples/check_srt.py) | [audio_to_srt.py](examples/audio_to_srt.py) | [Recordings to SRT](guides/recordings-to-srt.md) |
| Tables in a PDF, a scan or a photo | [pdf_tables.py](examples/pdf_tables.py) | [pdf_tables_to_excel.py](examples/pdf_tables_to_excel.py) | [PDF tables to Excel](guides/pdf-tables-to-excel.md) |

## Start

```bash
pip install -r requirements.txt
python examples/find_header.py report.xlsx
```

The scripts that use Apify need a token from [your Apify account](https://console.apify.com/settings/integrations):

```bash
export APIFY_TOKEN=your_token
python examples/excel_to_json.py https://example.com/report.xlsx rows.json
```

Each of these scripts sets a maximum cost for the run, so a very large file cannot surprise you. Change `max_total_charge_usd` if you need more.

## If your code stopped working with apify-client 3

In older versions the result of a run was a dictionary. Since version 3 it is an object, so `run["defaultDatasetId"]` ends with `TypeError: 'Run' object is not subscriptable`. Write `run.default_dataset_id` instead. The scripts here already do.

## Who makes this

File Orchard makes the three paid tools: [Spreadsheet to JSON](https://apify.com/fileorchard/spreadsheet-to-json), [Audio & Video Transcriber](https://apify.com/fileorchard/transcribe-audio-video) and [PDF & Image to Text](https://apify.com/fileorchard/pdf-image-to-text). The code and the guides were written with the help of AI, and the scripts were run on the sample files shown.

Found a file that breaks a script? Open an issue with a link to it.

Code: [MIT license](LICENSE).
