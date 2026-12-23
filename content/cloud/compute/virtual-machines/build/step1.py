import subprocess, sys

free = {"host-1": 8, "host-2": 8, "host-3": 8}      # free slots on each host
GUEST = "import sys; print('   ', sys.argv[1], 'is awake', flush=True)"

def place(size):
    for host in free:                               # the first host with enough room
        if free[host] >= size:
            free[host] -= size
            return host
    raise RuntimeError("InsufficientInstanceCapacity")

def launch(name, size):
    host = place(size)
    print(f"{name}: {size} slots on {host}, {free[host]} left there", flush=True)
    subprocess.run([sys.executable, "-c", GUEST, name], check=True)

if __name__ == "__main__":
    for name, size in [("checkout", 1), ("search", 4), ("reports", 6), ("archive", 8)]:
        launch(name, size)
    try:
        launch("payroll", 4)
    except RuntimeError as error:
        print("payroll:", error, "| free:", free)
