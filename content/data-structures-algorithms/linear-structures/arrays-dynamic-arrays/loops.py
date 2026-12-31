# Changing a list while a loop walks over it, and a view that forbids growing. python3 loops.py
def shown(text, values):
    print(f"{text:34}{values}")

balances = [-5, -3, 8, -1, 4]
for value in balances:                    # wrong: removing closes the gap, the loop goes on one seat too far
    if value < 0:
        balances.remove(value)
shown("removed inside the loop:", balances)

balances = [-5, -3, 8, -1, 4]
balances = [value for value in balances if value >= 0]
shown("a new list with those that stay:", balances)

balances = [-5, -3, 8, -1, 4]
for seat in range(len(balances) - 1, -1, -1):     # from the last seat to the first
    if balances[seat] < 0:
        del balances[seat]
shown("from the last to the first:", balances)

block = bytearray(b"choir")
view = memoryview(block)[0:2]             # the same bytes, no copy
view[0] = ord("C")
shown("written through the view:", block.decode())
try:
    block.append(33)
except BufferError as error:
    shown("append while the view lives:", error)
view.release()
block.append(33)
shown("append after view.release():", block.decode())
