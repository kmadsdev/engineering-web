# Eleven wishes in design 2: the same writes, only through setters.
def phone(visit):
    visit.set_start(6)
    visit.set_end(8)

def a_day_longer(visit):
    visit.set_end(visit.dates()[1] + 1)

def a_day_shorter(visit):
    visit.set_end(visit.dates()[1] - 1)

def a_day_earlier(visit):
    visit.set_start(visit.dates()[0] - 1)

def a_day_later(visit):
    visit.set_start(visit.dates()[0] + 1)

def next_week(visit):
    visit.set_start(visit.dates()[0] + 7)
    visit.set_end(visit.dates()[1] + 7)

def last_week(visit):
    visit.set_start(visit.dates()[0] - 7)
    visit.set_end(visit.dates()[1] - 7)

def weekend(visit):
    visit.set_start(13)
    visit.set_end(14)

def holidays(visit):
    visit.set_start(20)
    visit.set_end(28)

def same_as(visit, other):
    visit.set_start(other.dates()[0])
    visit.set_end(other.dates()[1])

def undo(visit, start, end):
    visit.set_start(start)
    visit.set_end(end)
