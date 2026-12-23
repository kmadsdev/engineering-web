# The exercises. Run: python3 answers.py 2   or   3   or   4
import sys
import step1, step2, step3

def two():                                         # the law adds an event
    step1.EVENTS.append("customer withdraws")      # the same list is used by all steps
    cells = step3.full()
    row = [cells[state, "customer withdraws"][0] for state in step1.STATES]
    print(len(cells), "cells, the new row:", " ".join(row))

def three():                                       # two parcels in one order: do they give the same answer to "cancel"?
    cells = step3.full()
    rule = {state: cells[state, "customer cancels"][0] for state in step1.STATES}
    pairs = [(a, b) for a in step1.STATES for b in step1.STATES]
    print(len(pairs), "pairs,", sum(rule[a] != rule[b] for a, b in pairs), "with two different rules")

def four():                                        # a second sentence for a cell that has one
    sentences = dict(step2.SENTENCES)
    sentences["R17"] = (["in the van"], "customer cancels", "canceled", "call the driver")
    try:
        step2.table(sentences)
    except ValueError as problem:
        print("stopped:", problem)

if __name__ == "__main__":
    {"2": two, "3": three, "4": four}[sys.argv[1]]()
