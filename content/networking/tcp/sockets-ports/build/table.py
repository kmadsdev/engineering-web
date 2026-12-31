# The sockets of this very program, as the kernel shows them: one desk, three players, two boards fetched.
# Run: python3 table.py       (needs lsof, which macOS has and most Linux systems offer)
import os, re, socket, subprocess
desk = socket.socket(); desk.bind(("127.0.0.1", 0)); desk.listen(8)
port = desk.getsockname()[1]
players = [socket.create_connection(("127.0.0.1", port)) for _ in range(3)]
boards = [desk.accept()[0] for _ in range(2)]                      # nobody fetches the third
players[0].sendall(b"22 to 18")                                    # and nobody reads this card
out = subprocess.run(["lsof", "-nP", "-a", "-p", str(os.getpid()), "-iTCP", "-Tqs"], capture_output=True, text=True).stdout
for line in out.splitlines()[1:]:
    fd, name = line.split()[3], line.split(" TCP ")[1]
    ends, state, unread = re.match(r"(\S+) \((\w+) QR=(\d+)", name).groups()
    print(f"descriptor {fd.rstrip('urw'):>2}  {ends:<34} {state:<12} {unread} bytes unread")
