# Eleven wishes in design 4: one call per wish. Many still read the inner list.
def phone(visit):
    visit.move(6, 8)

def a_day_longer(visit):
    start, end = visit.dates()
    visit.move(start, end + 1)

def a_day_shorter(visit):
    start, end = visit.dates()
    visit.move(start, end - 1)

def a_day_earlier(visit):
    start, end = visit.dates()
    visit.move(start - 1, end)

def a_day_later(visit):
    start, end = visit.dates()
    visit.move(start + 1, end)

def next_week(visit):
    start, end = visit.dates()
    visit.move(start + 7, end + 7)

def last_week(visit):
    start, end = visit.dates()
    visit.move(start - 7, end - 7)

def weekend(visit):
    visit.move(13, 14)

def holidays(visit):
    visit.move(20, 28)

def same_as(visit, other):
    visit.move(*other.dates())

def undo(visit, start, end):
    visit.move(start, end)
