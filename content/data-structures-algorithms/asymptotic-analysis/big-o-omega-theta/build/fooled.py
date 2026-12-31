"""Three ways to fool the meter. Run: python3 fooled.py small | lucky | sorted"""
import random, sys
from step3 import every_pair, guests, judge, measure, meter, show

def with_a_double(n):                      # the double stands at the front of the list
    names = guests(n)
    return [names[0]] + names[:-1]

def insertion_sort(numbers):
    for i in range(1, len(numbers)):
        x, j = numbers[i], i
        while j > 0 and numbers[j - 1] > x:
            numbers[j] = numbers[j - 1]
            j -= 1
        numbers[j] = x

way = sys.argv[1] if len(sys.argv) == 2 else ""
if way == "small":
    rows = measure(every_pair, n=4, limit=1e-4)
    show(rows)
    print("every_pair:", judge(rows))
elif way == "lucky":
    meter(every_pair, with_a_double)
elif way == "sorted":
    print("sorted lists")
    meter(insertion_sort, lambda n: list(range(n)))
    print("random lists")
    meter(insertion_sort, lambda n: random.sample(range(n), n))
else:
    sys.exit("say small, lucky or sorted")

