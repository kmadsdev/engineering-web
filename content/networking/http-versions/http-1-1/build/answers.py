# The answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import sys
from step2 import by_length, server
from step3 import by_pieces, in_pieces
from step4 import ANA, HOST, LEFTOVER, proxy

def note(extra, body):                          # a request to write something down
    return ("POST /notes HTTP/1.1\r\n" + HOST + extra + "\r\n").encode() + body

def one():
    parts = [b"Dear diary, ", b"today I saw a cat."]
    print(sum(map(len, parts)), "bytes of text,", len(in_pieces(parts)), "on the wire in 2 pieces,",
          len(in_pieces([b"".join(parts)])), "in 1")

def two():                                      # the clerks swap their rules
    hidden = b"GET /photos/13 HTTP/1.1\r\nContent-Length: 7\r\n\r\n"
    body = in_pieces([hidden])                  # "2e CR LF", the hidden request, 7 bytes of rest
    silas = note("Content-Length: 4\r\nTransfer-Encoding: chunked\r\n", body)
    send = proxy(server(by_length, []), by_pieces)
    ben = ANA.replace(b"/42", b"/7").replace(b"ana", b"ben")
    for name, request in (("Silas", silas), ("Ana", ANA), ("Ben", ben)):
        print(name, "gets", send(request)[1])

def three():                                    # the leftover is a note that swallows Ana's request
    start = b"POST /notes HTTP/1.1\r\nContent-Length: %d\r\n\r\n" % len(ANA)
    body = b"0\r\n\r\n" + start
    silas = note(f"Content-Length: {len(body)}\r\nTransfer-Encoding: chunked\r\n", body)
    log = []
    send = proxy(server(by_pieces, log), by_length)
    send(silas)
    print("Ana gets", send(ANA)[1])
    print("the server noted:", log[1][2])

def four():                                     # a server that answers before it has read the body
    silas = (f"GET /photos/42 HTTP/1.1\r\n{HOST}Content-Length: {len(LEFTOVER)}\r\n\r\n").encode() + LEFTOVER
    lazy = lambda strip, fields: b""
    for name, rule in (("body forgotten:", lazy), ("body read:     ", by_length)):
        send = proxy(server(rule, []), by_length)
        send(silas)
        print(name, "Ana gets", send(ANA)[1])

if __name__ == "__main__":
    [one, two, three, four][int(sys.argv[1]) - 1]()
