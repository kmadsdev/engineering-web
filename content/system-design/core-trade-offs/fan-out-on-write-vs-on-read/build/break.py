# Break it. Run: python3 break.py copies   or   late   or   line
import sys
from step3 import *
import step2, step3

def copies():                              # the box holds whole posts, and Lua's sits in every box
    for p in followers[LUA]: box[p].append("concert on Saturday")
    print(f"Lua deletes her post: {len(followers[LUA]):,} boxes to clean, 100 per tick")
    for now, p in enumerate(followers[LUA]):
        if now % 100 == 0 and now // 100 in (0, 50, 150): print(f"tick {now // 100:3}: Rui's box:", box[RUI])
        box[p].remove("concert on Saturday")

def late():                                # Rui's app asks "what's newer than the last number I've seen?"
    step2.post(LUA, 1); step2.post(ANA, 2); step2.post(LUA, 3)
    queue.remove((RUI, 3)); queue.appendleft((RUI, 3))                        # another worker was quicker with number 3
    seen = 0
    for now in range(1, 451):
        tick()
        if now in (40, 240, 440):
            new = [n for n in read_box(RUI) if n > seen]; seen = max(new + [seen])
            print(f"tick {now:3}: newer than before: {new}   in his box: {read_box(RUI)}")

def line():                                # Lua loses followers and falls below the line
    post(LUA, 1); print("Lua above the line, Rui sees", read(RUI))
    step3.LINE = PEOPLE + 1                # from now on she's copied like everybody else
    print("Lua below the line, Rui sees", read(RUI))
    post(LUA, 2)
    while queue: tick()
    print("after her next post, Rui sees", read(RUI))

{"copies": copies, "late": late, "line": line}[sys.argv[1]]()
