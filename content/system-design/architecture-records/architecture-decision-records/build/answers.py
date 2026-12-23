"""Answers to the exercises. Run: python3 answers.py 1|2|3|4"""
import sys, tempfile
from step1 import new, number_of, pages
from step2 import find, set_status, shop, status_of, supersede
from step3 import check, links

def one(folder):
    find(folder, 31).unlink()
    print("after deleting 0031:", *check(folder), sep="\n  ")
    print("next page:", new(folder, "Mails wait in a queue", "2026-03-04").name)
    print("now:", *check(folder), sep="\n  ")

def newest(folder, number, seen=()):
    """Follows "Superseded by" from page to page. A circle would never end, so it's an error."""
    if number in seen:
        raise ValueError(f"circle: {[*seen, number]}")
    for word, target in links(find(folder, number)):
        if word == "Superseded by":
            return newest(folder, target, (*seen, number))
    return number

def two(folder):
    new(folder, "The list my orders has its own table", "2027-01-15")
    supersede(folder, 31, by=32)
    print("0007 leads to", newest(folder, 7), "| check:", check(folder))
    set_status(find(folder, 32), "Superseded by ADR-0007")
    try:
        newest(folder, 7)
    except ValueError as error:
        print(error)

def ends(folder):
    """A chain of replaced pages must end at one that is accepted."""
    found = []
    for page in pages(folder):
        last = newest(folder, number_of(page))
        state = status_of(find(folder, last)).splitlines()[0]
        if last != number_of(page) and state != "Accepted":
            found.append(f"{page.name[:4]} leads to {last:04}, and that page is: {state}")
    return found

def three(folder):
    page = find(folder, 31)
    set_status(page, status_of(page).replace("Accepted", "Abandoned", 1))
    print("check:", check(folder), "| ends:", *ends(folder))

def four(folder):
    gone = 1 - 0.9 ** 5                                       # one person has left after five years
    print(f"one: {gone:.1%}, all three: {gone ** 3:.1%}, two of them: {gone ** 2:.1%}")

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        shop(folder)
        answer = {"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]
        answer(folder)
