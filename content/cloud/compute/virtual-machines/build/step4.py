import json, os, signal, subprocess, sys, threading
from urllib.error import URLError
from step2 import call, serve

def announce(server):                               # tell the parent the port, then work
    threading.Thread(target=lambda: (sys.stdin.read(), os._exit(0)), daemon=True).start()
    print(server.server_port, flush=True)           # the line above: end when the parent is gone
    server.serve_forever()

def child(*args):                                   # start one more process of this file
    p = subprocess.Popen([sys.executable, __file__, *map(str, args)],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    return p, int(p.stdout.readline())

def guest(name):
    announce(serve(lambda *request: (200, f"{name} sold a ticket")))

def host(slots):                                    # knows its own guests, whoever is at the reception
    guests, running = {}, []
    def answer(method, path, headers, body):
        if method == "POST":
            process, guests[body] = child("guest", body)
            running.append(process)
        return 200, json.dumps({"free": int(slots) - len(guests), "guests": guests})
    announce(serve(answer))

def control(*ports):
    lease = {}                                      # hosts that have checked in, and their state
    def answer(method, path, headers, body):
        if path == "/check-in":
            lease.update({p: json.loads(call(p, "/")[1]) for p in ports})
        if path == "/launch":
            for p in lease:
                if lease[p]["free"]:
                    lease[p] = json.loads(call(p, "/", "POST", body=body)[1])
                    return 200, str(lease[p]["guests"][body])
            return 503, "InsufficientInstanceCapacity"
        return 200, f"{len(lease)} hosts, {sum(len(s['guests']) for s in lease.values())} guests"
    announce(serve(answer))

def main():
    hosts = [child("host", 2) for _ in range(3)]
    ports = [port for _, port in hosts]
    reception, api = child("control", *ports)
    print("1 check-in:  ", call(api, "/check-in")[1])
    shops = [int(call(api, "/launch", "POST", body=n)[1]) for n in ("checkout", "search")]
    print("2 launched:  ", call(api, "/")[1])
    reception.send_signal(signal.SIGKILL); reception.wait()
    print("3 reception is dead")
    print("4 old guests:", [call(p, "/")[1] for p in shops])
    try:
        call(api, "/launch", "POST", body="payroll")
    except URLError:
        print("5 new guest:  connection refused")
    reception, api = child("control", *ports)
    print("6 restarted: ", call(api, "/")[1], "|", *call(api, "/launch", "POST", body="payroll"))
    print("7 check-in:  ", call(api, "/check-in")[1])
    print("8 new guest: ", call(int(call(api, "/launch", "POST", body="payroll")[1]), "/")[1])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        role = globals()[sys.argv[1]]               # guest, host or control
        role(*sys.argv[2:])
    else:
        main()
