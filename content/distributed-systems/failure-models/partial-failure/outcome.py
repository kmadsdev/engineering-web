# Five things that can happen to a request, and what each lets the client conclude. Run: python3 outcome.py
import socket
import threading

LIMIT = 1.0

def debit(port, line):
    try:
        road = socket.create_connection(("127.0.0.1", port), timeout=LIMIT)
    except OSError:                          # nobody opened. Says nothing about earlier tries
        return "not sent", "no connection"
    with road:
        try:
            road.sendall(line)
            answer = road.recv(100).decode(errors="replace").strip()
        except OSError as error:             # it was sent. Whether it was done, nobody says
            return "unknown", "silence" if isinstance(error, socket.timeout) else "connection reset"
    if answer.startswith("done"):
        return "done", answer
    if answer.startswith("refused"):
        return "refused", answer
    return "unknown", answer or "closed without an answer"

def bank(door, answer):                      # takes one request and behaves as it's told
    road, _ = door.accept()
    road.recv(100)
    if answer is None:
        threading.Event().wait(1.5 * LIMIT)
    elif answer:
        road.sendall(answer)
    road.close()

if __name__ == "__main__":
    print(f"{'the bank':28}{'the client sees':30}outcome")
    for name, answer in (("does it", b"done 17\n"), ("says no", b"refused: balance too low\n"), ("has its door shut", "shut"),
                         ("hangs up after the request", b""), ("says nothing", None)):
        door = socket.create_server(("127.0.0.1", 0))
        port = door.getsockname()[1]
        if answer == "shut":
            door.close()
        else:
            threading.Thread(target=bank, args=(door, answer), daemon=True).start()
        outcome, seen = debit(port, b"debit 17 7 100.00\n")
        print(f"{name:28}{seen:30}{outcome}")
        door.close()
