# Step 4: the same with two real processes and real messages (UDP). The fog is a list: it says which
# messages of payment 17 get lost. Run: python3 step4.py
import json, socket, subprocess, sys

def service():
    """The second process. It keeps the ledger, and says what it does."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("127.0.0.1", 0))
    print(sock.getsockname()[1], flush=True)     # tell the terminal our port
    ledger = {}
    while True:
        data, sender = sock.recvfrom(1000)
        message = json.loads(data)
        if message["type"] == "stop":
            return print(json.dumps(ledger), flush=True)
        known = message["number"] in ledger
        ledger.setdefault(message["number"], message["amount"])
        reply = {"number": message["number"], "try": message["try"], "result": "approved", "known": known}
        sock.sendto(json.dumps(reply).encode(), sender)

def terminal(lost):
    child = subprocess.Popen([sys.executable, __file__, "service"], stdout=subprocess.PIPE, text=True)
    try:
        address = ("127.0.0.1", int(child.stdout.readline()))
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(1.0)                     # one second of patience, as on the page
        for attempt in range(1, 6):
            pay = {"type": "pay", "number": "17", "amount": 100, "try": attempt}
            if ("request", attempt) not in lost:
                sock.sendto(json.dumps(pay).encode(), address)
            try:
                reply = json.loads(sock.recv(1000))
                if ("reply", attempt) in lost:   # the fog swallows it: wait on, as if it never came
                    reply = json.loads(sock.recv(1000))
                print(f"try {attempt}: {reply['result']}", "(the service knew 17 already)" * reply["known"])
                break
            except socket.timeout:
                print(f"try {attempt}: no answer")
        sock.sendto(b'{"type": "stop"}', address)
        print("ledger of the service:", child.stdout.readline().strip())
    finally:
        child.kill()
        child.wait()

if __name__ == "__main__":
    if sys.argv[1:] == ["service"]:
        service()
    else:
        terminal(lost=[("request", 1), ("reply", 2)])
