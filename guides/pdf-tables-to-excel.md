# PDF tables to Excel in Python: first find out if the PDF is a scan

There are two kinds of PDF. One carries its own text, and Python can copy the tables for free. The other is a stack of pictures, and a library that copies text finds nothing in it. So the first step is to find out which kind you have.

## Is it a scan?

With [pdfplumber](https://github.com/jsvine/pdfplumber) the test is short. A scanned page has a picture and no characters:

```python
import pdfplumber

def is_scan(page):
    return not page.chars and bool(page.images)

with pdfplumber.open("report.pdf") as pdf:
    print([page.page_number for page in pdf.pages if is_scan(page)])
```

## Free: PDFs with their own text

[pdf_tables.py](../examples/pdf_tables.py) saves every table as a sheet in one Excel file, and lists the scanned pages it had to skip:

```bash
python examples/pdf_tables.py ca-warn-report.pdf tables.xlsx
# 17 tables found, 0 scanned pages

python examples/pdf_tables.py linn.pdf
# 0 tables found, 1 scanned pages
# These pages are pictures and need OCR: [1]
```

The first file is a [16-page layoff report](https://raw.githubusercontent.com/jsvine/pdfplumber/stable/examples/pdfs/ca-warn-report.pdf) from the pdfplumber examples. The second is a [scan](https://raw.githubusercontent.com/ocrmypdf/OCRmyPDF/main/tests/resources/linn.pdf) from the OCRmyPDF tests.

Look at the cells before you use them. In the layoff report some dates come out as `0 3 / 2 5 / 2 0 16`, because of the way the file places its digits. For columns that should hold no spaces, one line repairs it:

```python
import re

print(re.sub(r"\s", "", "0 3 / 2 5 / 2 0 16"))  # 03/25/2016
```

## Paid: scans, photos and mixed files

[PDF & Image to Text](https://apify.com/fileorchard/pdf-image-to-text) looks at every page, copies the text where there is one and reads the picture where there is not. [pdf_tables_to_excel.py](../examples/pdf_tables_to_excel.py) saves its Excel file:

```bash
export APIFY_TOKEN=your_token
python examples/pdf_tables_to_excel.py
# 2.png: 1 pages read, 1 tables
# saved 2.xlsx
```

The sample is a [picture of a table without any lines](https://raw.githubusercontent.com/xavctn/img2table/main/examples/data/borderless/2.png). The first rows of the sheet:

| Document Title | Description | Year |
| --- | --- | --- |
| Declaration of Independence | Statement adopted by the Continental Congress declaring independence from the British Empire. | 1776 |
| Bill of Rights | The first ten amendments of the U.S. Constitution guaranteeing rights and freedoms. | 1791 |

## How far to trust it

- On the 158 tables of the ICDAR 2013 competition, about 95% of the neighbouring cells came out right from PDFs with text, and 94% when the same pages were scans.
- That still means mistakes. For money, add up a column and compare it with the total on the page.
- Handwriting does not work.
- The picture above costs $0.0062 on the free Apify plan, and a 20-page scan $0.063. Pages without text cost nothing.

## Which one to use

- **Digital PDFs, simple tables:** pdfplumber. It is free and good.
- **Scans, and you like to set things up yourself:** [OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) adds a text layer to a scan, and [img2table](https://github.com/xavctn/img2table) finds tables in pictures. Both are free.
- **Scans, photos, or a pile of files you have not looked at, and no wish to install OCR:** the paid tool.

---

*File Orchard makes PDF & Image to Text. This guide was written with the help of AI, and its scripts were run on the files shown.*
