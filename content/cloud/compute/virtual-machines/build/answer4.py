from step1 import free, place

done = {}                                           # token -> what was answered the first time

def launch(token):
    if token not in done:
        done[token] = f"i-{len(done) + 1:04x} on {place(1)}"
    return done[token]

print("first call:   ", launch("order-7731"))
print("sent again:   ", launch("order-7731"))       # the first answer got lost on the way
print("another token:", launch("order-7732"))
print("slots taken:  ", 24 - sum(free.values()))
