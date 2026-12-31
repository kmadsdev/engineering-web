# Exercise 1: the check that PageStore can't pass.
from break_it import PageStore
from step4 import CHECKS, in_memory, need, report
from step5 import STORES

def list_of_1001(s):                             # one more than a page of the largest known server
    names = [f"{i:04}" for i in range(1001)]
    for name in reversed(names): s.put(name, b"")
    need(s.list() == names, f"{len(s.list())} names")

report([list_of_1001], PageStore=in_memory(PageStore), **STORES)
