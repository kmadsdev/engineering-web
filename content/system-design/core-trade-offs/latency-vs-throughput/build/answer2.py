# Exercise 2: nobody waits for company. Run: python3 answer2.py
from step1 import EVENING, run
from step3 import fill

def writer(line, log):
    while batch := fill(line, limit=0): log.ride(batch)

run(writer, EVENING)
