# Step 4: the box holds only numbers. Text, deletes and blocks are looked up at the end. Run: python3 step4.py
from step3 import *
text = {}                                  # the one place where a post really lives
blocked = set()                            # (author, reader)

def publish(author, number, words): text[number] = (author, words); post(author, number)

def feed(p, size=3):
    page = []
    for number in read(p):                 # up to 20 numbers for a page of 3: some may be gone
        if number not in text: continue
        author, words = text[number]
        if author in follows[p] and (author, p) not in blocked: page.append(words)
        if len(page) == size: break
    return page

if __name__ == "__main__":
    publish(LUA, 1, "concert on Saturday")
    publish(ANA, 2, "Theo is here! Party on Friday")
    tick()
    print("Rui sees      ", feed(RUI))
    text[2] = (ANA, "Theo is here! Party on Thursday"); print("corrected     ", feed(RUI), " writes: 1")
    del text[1];                                        print("Lua deletes   ", feed(RUI), " writes: 1")
    blocked.add((ANA, RUI));                            print("Ana blocks Rui", feed(RUI), " writes: 1")
    print("still in Rui's box:", box[RUI])
