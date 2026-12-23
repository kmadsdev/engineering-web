"""Exercise 2: somebody copies a whole slip, seal and all, and hands it in again.
Run: python3 replay.py"""
from step2 import serve, send
from step3 import answer, running

port = serve(answer).server_port
bare = "Action=RunInstances&Count=2"
numbered = bare + "&ClientToken=slip-1"
send(port, bare); send(port, bare)
print("without a slip number, sent twice:", len(running), "machines")
running.clear()
send(port, numbered); send(port, numbered)
print("with a slip number, sent twice:   ", len(running), "machines")
