"""Answers to the exercises: python3 answers.py 1 | 2 | 3 | 4"""
import re
import sys
from collections import defaultdict
from pathlib import Path


def answer1():
    for groups in (4, 6, 8, 10):
        print(groups, "groups:", groups * (groups - 1) // 2, "pairs,", 3 * groups * (groups - 1), "questions a week")


def answer2():
    from step2 import SHOE, placed

    def mail_from(note):                       # Messages: an order is a sentence to a person
        pieces = sum(line["quantity"] for line in note["lines"])
        return f"Order {note['order']}: {pieces} things for {note['total_cents'] / 100:.2f} EUR"

    def messages_test(make_note):
        return "green" if mail_from(make_note(SHOE)) == "Order 8412907: 3 things for 79.00 EUR" else "RED"
    print(mail_from(placed(SHOE)))
    print("test:", messages_test(placed))


def answer3():
    skip = set("a an the is of and or no not with for when until never only each we to by at in per one two "
               "that it its she be can has goes after before without somebody if although between".split())
    near = defaultdict(lambda: defaultdict(set))
    for row in Path(__file__).with_name("sentences.txt").read_text().splitlines():
        team, sentence = row.split("\t")
        words = re.findall(r"[a-z]+", sentence.lower().replace("orders", "order"))
        for word in ("order", "customer", "card", "address"):
            if word in words:
                near[word][team] |= {w for w in words if w not in skip and w != word}
    for word, teams in near.items():
        print(f"{word}:")
        for team, others in teams.items():
            rest = set().union(*(o for t, o in teams.items() if t != team))
            print(f"  {team:9}{len(others & rest):2} of {len(others):2} companions shared, own: "
                  + ", ".join(sorted(others - rest)[:6]))


def answer4():
    customers = {88213: "Ana Reis"}                                          # Buying
    invoices = {5512: {"customer": 88213, "bill_to": "Ana Reis", "keep_until": 2034}}   # Books
    todo = [("CustomerErased", 88213, 2026), ("CustomerErased", 88213, 2035)]
    customers.pop(88213)
    for _, who, year in todo:                  # Books hears the same message and applies its own rule
        for number, row in list(invoices.items()):
            if row["customer"] == who and year > row["keep_until"]:
                del invoices[number]
        print(year, "Buying:", customers, " Books:", invoices)


if __name__ == "__main__":
    globals()["answer" + sys.argv[1]]()
