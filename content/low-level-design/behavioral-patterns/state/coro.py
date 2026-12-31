# coro.py: what an async function remembers while it waits. Python builds the state machine, we only look into it.
class Wait:
    def __init__(self, what): self.what = what
    def __await__(self): return (yield self.what)

async def watch():
    failed = 0
    while True:
        event = await Wait("ready, lost or timer")          # OPENING
        if event == "ready":
            break
        failed += 1
        await Wait("the timer")                             # WAITING
    event = await Wait("close or lost")                     # OPEN
    return failed

run = watch()
for event in (None, "lost", "timer", "ready"):
    waits_for = run.send(event)
    frame = run.cr_frame
    print(f"{str(event):6} -> line {frame.f_lineno}, instruction {frame.f_lasti:3}, keeps {frame.f_locals}, waits for {waits_for}")
run.close()
