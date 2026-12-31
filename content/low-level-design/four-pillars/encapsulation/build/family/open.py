# Eleven people, eleven wishes. Design 1: everybody writes the days.
def phone(visit):
    visit.days[0] = 6
    visit.days[1] = 8

def a_day_longer(visit):
    visit.days[1] += 1

def a_day_shorter(visit):
    visit.days[1] -= 1

def a_day_earlier(visit):
    visit.days[0] -= 1

def a_day_later(visit):
    visit.days[0] += 1

def next_week(visit):
    visit.days[0] += 7
    visit.days[1] += 7

def last_week(visit):
    visit.days[0] -= 7
    visit.days[1] -= 7

def weekend(visit):
    visit.days[0] = 13
    visit.days[1] = 14

def holidays(visit):
    visit.days[0] = 20
    visit.days[1] = 28

def same_as(visit, other):
    visit.days[0] = other.days[0]
    visit.days[1] = other.days[1]

def undo(visit, start, end):
    visit.days[0] = start
    visit.days[1] = end
