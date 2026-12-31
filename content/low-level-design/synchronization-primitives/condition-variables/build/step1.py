# Step 1: look again and again. It works, and it costs.
import threading, time

door = threading.Lock()          # only one at a time in the hen house
nest = []
looks = 0

def minh():
    global looks
    eaten = 0
    while eaten < 5:
        with door:               # go in, look, go out again
            looks += 1
            if nest:
                nest.pop()
                eaten += 1
                continue
        time.sleep(0.001)        # a millisecond in the yard, then once more

child = threading.Thread(target=minh)
child.start()
for egg in range(5):
    time.sleep(0.1)              # Grandpa finds an egg every tenth of a second
    with door:
        nest.append(egg)
child.join()
print("5 eggs eaten")
print("more than 100 looks into an empty nest:", looks - 5 > 100)
