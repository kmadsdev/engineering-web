import threading, time
import step3, step4

SEEN, LOCK = {}, threading.Lock()                               # a table with a unique key

def store_once(service, event):
    key = f"order-{event['order']}"                             # the same for every repeat
    with LOCK:
        first = key not in SEEN
        if first:
            SEEN[key] = "working"                               # one step: look and write
    if not first:
        return {"pdf": None, "note": "already " + SEEN[key]}
    try:
        r = step4.store(service, event)
    except Exception:
        del SEEN[key]                                           # failed: the next one may try
        raise
    SEEN[key] = "done"
    return r

if __name__ == "__main__":
    service = step3.Service(limit=20)
    heard = step4.impatient(lambda e: store_once(service, e), {"order": 7731}, patience=0.15)
    time.sleep(2)
    print(heard)
    print("asked once more:", store_once(service, {"order": 7731})["note"])
    print("PDFs in the bucket:", step4.STORED)
    service.stop()
