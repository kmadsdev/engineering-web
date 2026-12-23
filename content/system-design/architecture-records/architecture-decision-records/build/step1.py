"""Step 1: write a page, and give it the next free number."""
import re, tempfile
from pathlib import Path

PAGE = """# {number}. {title}

Date: {day}

## Status

{status}

## Context

{context}

## Decision

{decision}

## Consequences

{consequences}
"""
EMPTY = dict(context="What is true today, with numbers?", decision="We will ...", consequences="What gets worse?")
TITLES = ["Keep decisions next to the code", "PostgreSQL holds the orders", "One interface for all payment providers",
          "Order numbers carry no date", "Prices are copied into the order", "Orders are never deleted",
          "The list my orders reads a copy"]

def pages(folder):
    return sorted(Path(folder).glob("[0-9]*.md"))

def number_of(page):
    return int(page.name.split("-")[0])

def new(folder, title, day, status="Accepted", **parts):
    number = max([number_of(p) for p in pages(folder)], default=0) + 1
    name = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    page = Path(folder) / f"{number:04}-{name}.md"
    page.write_text(PAGE.format(number=number, title=title, day=day, status=status, **{**EMPTY, **parts}))
    return page

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        for title in TITLES:
            page = new(folder, title, "2022-10-07")
        print(*[p.name for p in pages(folder)], sep="\n")
        print("\n" + page.read_text()[:75] + "...")
