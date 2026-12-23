import threading, time
import step3

STORED = []                                                     # the bucket for the PDFs

def store(service, event):                                      # what the function does with its result
    r = service.call(event)
    STORED.append(r["pdf"])
    return r

def impatient(send, event, patience, tries=3):                  # a caller with a time limit
    for attempt in range(1, tries + 1):
        got = []
        t = threading.Thread(target=lambda: got.append(send(event)))
        t.start()
        t.join(patience)
        if got:
            return f"attempt {attempt} heard: {got[0].get('note', 'here is the PDF')}"
        print(f"  attempt {attempt}: nothing heard after {patience} s, calls again")
    return "gave up"

if __name__ == "__main__":
    service = step3.Service(limit=20)
    heard = impatient(lambda e: store(service, e), {"order": 7731}, patience=0.15)
    time.sleep(2)                                               # let the late one finish too
    print(heard)
    print("PDFs in the bucket:", STORED)
    service.stop()
