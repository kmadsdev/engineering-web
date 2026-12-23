# Step 3: Tilda clicks five times, and the family moves after the third. Run: python3 step3.py 302   or   301
import sys
from step2 import start, talk

def click(server, name, address_book):
    if name in address_book:                 # a 301 was here before: nobody asks the window
        return address_book[name], "own address book"
    head = talk(server, f"GET /{name} HTTP/1.1\nHost: curto.example\n\n").split("\r\n")
    place = next(line[10:] for line in head if line.startswith("Location: "))
    if " 301 " in head[0]:
        address_book[name] = place           # "for good", so she writes it down
    return place, "window"

if __name__ == "__main__":
    server, book = start(int(sys.argv[1])), {}
    talk(server, "POST /links HTTP/1.1\nHost: x\nContent-Length: 31\n\nhttps://example.com/mill-lane-4")
    for i in range(1, 6):
        if i == 4:
            with server.db:
                server.db.execute("UPDATE links SET url = 'https://example.com/harbor-9' WHERE n = 812")
            print("  -- the family moves to harbor-9 --")
        place, source = click(server, "D6", book)
        print(f"letter {i} goes to {place[20:]:12}  asked: {source}")
    print("the window counted", server.clicks, "of 5")
