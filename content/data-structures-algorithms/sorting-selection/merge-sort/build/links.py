"""Merge sort for a linked list: no photo moves, only the links change. Run: python3 links.py"""
import itertools

class Photo:
    def __init__(self, day, place, next=None):
        self.day, self.place, self.next = day, place, next

def merge(a, b):
    head = tail = Photo(None, None)         # stands in front of the result
    while a and b:
        if a.day <= b.day:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b                      # one link brings the whole rest
    return head.next

def sort(photo):
    waiting = []                            # waiting[k] is empty or a sorted list of 2**k photos
    while photo:
        pile, photo, pile.next = photo, photo.next, None
        k = 0
        while k < len(waiting) and waiting[k]:
            pile, waiting[k] = merge(waiting[k], pile), None        # the older list stands left
            k += 1
        if k == len(waiting):
            waiting.append(None)
        waiting[k] = pile
    result = None
    for pile in waiting:                    # from the youngest to the oldest
        if pile:
            result = merge(pile, result)
    return result

def chain(days):
    head = None
    for place in range(len(days) - 1, -1, -1):
        head = Photo(days[place], place, head)
    return head

def read(photo):
    while photo:
        yield photo.day, photo.place
        photo = photo.next

tried = 0
for n in range(7):
    for days in itertools.product(range(3), repeat=n):
        assert list(read(sort(chain(days)))) == sorted((d, p) for p, d in enumerate(days))
        tried += 1
print(tried, "lists sorted, equal days in their old order")
print(*(day for day, _ in read(sort(chain([5, 2, 9, 1, 5, 6, 3, 8])))))
