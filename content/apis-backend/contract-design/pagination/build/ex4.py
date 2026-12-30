from step1 import by_offset
from step3 import list_orders

pages, cursor = 0, None
while True:
    page = list_orders(cursor, 100)
    pages += 1
    if not page["has_more"]: break
    cursor = page["next_cursor"]
print("1,000 orders, limit 100, one row more is read:", pages, "requests")
pages = 0
while len(by_offset(pages * 100, 100)) == 100: pages += 1
print("the same, stopped by the first page that isn't full:", pages + 1, "requests")
