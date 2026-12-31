# Eleven wishes in design 5: every wish returns a new range.
def phone(visit):
    return visit.move(6, 8)

def a_day_longer(visit):
    return visit.move(visit.start, visit.end + 1)

def a_day_shorter(visit):
    return visit.move(visit.start, visit.end - 1)

def a_day_earlier(visit):
    return visit.move(visit.start - 1, visit.end)

def a_day_later(visit):
    return visit.move(visit.start + 1, visit.end)

def next_week(visit):
    return visit.move(visit.start + 7, visit.end + 7)

def last_week(visit):
    return visit.move(visit.start - 7, visit.end - 7)

def weekend(visit):
    return visit.move(13, 14)

def holidays(visit):
    return visit.move(20, 28)

def same_as(visit, other):
    return visit.move(other.start, other.end)

def undo(visit, start, end):
    return visit.move(start, end)
