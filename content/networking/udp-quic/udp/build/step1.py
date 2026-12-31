# Two mailboxes and three notes. Run: python3 step1.py
import socket


def mailbox():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)    # SOCK_DGRAM means UDP
    s.bind(("127.0.0.1", 0))                                # this computer only, any free port
    s.settimeout(1)                                         # never wait forever for a note
    return s


if __name__ == "__main__":
    fergus, nerys = mailbox(), mailbox()
    loft = nerys.getsockname()
    print("sendto returns", fergus.sendto(b"NOTE 1 Moreau leads", loft))
    print("sendto returns", fergus.sendto(b"NOTE 2 Costa 40 s behind", loft))
    print("read up to 100 bytes:", nerys.recvfrom(100)[0])
    print("read up to  10 bytes:", nerys.recvfrom(10)[0])
    nerys.close()                                           # the loft is gone
    print("sendto returns", fergus.sendto(b"NOTE 3 Moreau has a flat", loft))
