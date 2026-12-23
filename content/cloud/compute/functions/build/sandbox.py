"""One taxi. Started by the service with an address, for example http://127.0.0.1:5000/3"""
import json, sys, threading, time, urllib.request

URL = sys.argv[1]
ticks = 0

def timer():                                        # a thread of ours that should tick every 10 ms
    global ticks
    while True:
        time.sleep(0.010)
        ticks += 1

time.sleep(0.300)                                   # init, once per sandbox: fetch the child seat
threading.Thread(target=timer, daemon=True).start()
rides = 0

def handler(event):                                 # your function, once per request
    time.sleep(event.get("ms", 180) / 1000)         # draw the PDF
    return {"pdf": f"ticket-{event['order']}.pdf"}

while True:                                         # the loop that makes it a function
    with urllib.request.urlopen(URL + "/next") as answer:       # waits here until there's work
        request_id, event = answer.headers["Request-Id"], json.load(answer)
    rides += 1
    result = dict(handler(event), rides=rides, ticks=ticks)
    urllib.request.urlopen(f"{URL}/{request_id}/response", json.dumps(result).encode()).close()
