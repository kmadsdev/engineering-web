# Exercise 2: one jar per site in the address bar. Run: python3 ex2.py
from collections import defaultdict

import step4

PHOTO = "https://photographer.example/stand.js"
jars = defaultdict(step4.Jar)                                # Partitioned: the site in the address bar picks the jar


def visit(fair, number):
    jar = jars[step4.site(fair)]
    known = jar.header(PHOTO, sent_by=fair, new_page=False)
    if known == "(none)":
        jar.store(PHOTO, f"guest=P-{number}; Path=/; Secure; SameSite=None; Partitioned")
    print(f"{fair:26s} the photographer reads {known}")


for number, fair in enumerate(["www.lanterns.example", "horses.example", "tickets.lanterns.example"], start=77):
    visit(fair, number)
assert len(jars) == 2
