"""Tables from a PDF to Excel, for PDFs that carry their own text. Free, runs on your machine.

    python examples/pdf_tables.py report.pdf tables.xlsx
"""
import sys

import pdfplumber
from openpyxl import Workbook


def is_scan(page):
    """True when the page is only a picture, so there is no text to copy."""
    return not page.chars and bool(page.images)


if __name__ == "__main__":
    source, target = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "tables.xlsx"
    book, scans = Workbook(), []
    book.remove(book.active)
    with pdfplumber.open(source) as pdf:
        for page in pdf.pages:
            if is_scan(page):
                scans.append(page.page_number)
            for n, table in enumerate(page.extract_tables(), 1):
                sheet = book.create_sheet(f"Page {page.page_number} table {n}")
                for row in table:
                    sheet.append([cell or "" for cell in row])
    if book.sheetnames:
        book.save(target)
    print(f"{len(book.sheetnames)} tables found, {len(scans)} scanned pages")
    if scans:
        print("These pages are pictures and need OCR:", scans)
