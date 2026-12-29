"""Check whether subtitles are comfortable to read. Free, runs on your machine.

    python examples/check_srt.py film.srt
"""
import re
import sys

MAX_LINES, MAX_CHARS, MAX_SECONDS, MAX_SPEED = 2, 42, 7, 20  # speed in characters per second
TIME = r"(\d+):(\d\d):(\d\d)[,.](\d{3})"


def seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def check(text):
    """Yield (number of the subtitle, what is wrong with it)."""
    last_end = 0
    for n, block in enumerate(re.split(r"\n\s*\n", text.replace("\r", "").strip()), 1):
        times = re.search(TIME + r"\s*-->\s*" + TIME, block)
        if not times:
            yield n, "no time line"
            continue
        start, end = seconds(*times.groups()[:4]), seconds(*times.groups()[4:])
        lines = [x for x in block[times.end():].split("\n") if x.strip()]
        length = sum(len(x) for x in lines)
        if len(lines) > MAX_LINES:
            yield n, f"{len(lines)} lines"
        if any(len(x) > MAX_CHARS for x in lines):
            yield n, f"a line of {max(len(x) for x in lines)} characters"
        if end - start > MAX_SECONDS:
            yield n, f"{end - start:.1f} seconds on screen"
        if end <= start:
            yield n, "ends before it starts"
        elif length / (end - start) > MAX_SPEED:
            yield n, f"{length / (end - start):.0f} characters per second"
        if start < last_end:
            yield n, "overlaps the one before"
        last_end = end


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig") as f:
        problems = list(check(f.read()))
    for n, problem in problems:
        print(f"Subtitle {n}: {problem}")
    print(f"{len(problems)} problems found")
