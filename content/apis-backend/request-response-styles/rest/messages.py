# The messages of the slow motion, byte by byte, from the server of build/step2.py. Run: python3 messages.py
import pathlib, socket, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent / "build"))
from step1 import folders, open_counter
from step2 import Guarded, versions

PATH = "/v1/orders/ord_7Q2M9KX4/delivery"
folders[PATH], versions[PATH] = {"phone": "4010", "leave_at": "baker"}, 7
class Orchard(Guarded): label = "private, no-cache"
port = open_counter(Orchard)

def talk(title, method, body="", **fields):
    lines = [f"{method} {PATH} HTTP/1.1", "Host: api.orchard.example"]
    lines += [f"{name.replace('_', '-')}: {value}" for name, value in fields.items()]
    if body: lines += ["Content-Type: application/json", f"Content-Length: {len(body)}"]
    question = "\r\n".join(lines) + "\r\n\r\n" + body
    with socket.create_connection(("127.0.0.1", port), timeout=5) as line:
        line.sendall(question.encode()); line.settimeout(0.3); answer = b""
        try:
            while part := line.recv(65536): answer += part
        except socket.timeout: pass
    answer = answer.decode(); size = len(answer.partition("\r\n\r\n")[2])
    print(f"=== {title}: {len(question)} B up, {len(answer)} B down, {size} of them body")
    print(question.replace("\r\n", "\n").rstrip("\n")); print()
    print(answer.replace("\r\n", "\n").rstrip("\n")); print()

talk("Ines looks", "GET", Accept="application/json")
talk("Ines saves", "PUT", '{"phone":"5020","leave_at":"baker"}', If_Match='"7"')
talk("Tom saves", "PUT", '{"phone":"4010","leave_at":"florist"}', If_Match='"7"')
talk("Tom looks again", "GET", Accept="application/json", If_None_Match='"7"')
talk("Tom saves again", "PUT", '{"phone":"5020","leave_at":"florist"}', If_Match='"8"')
talk("Ines asks whether her copy is still good", "GET", Accept="application/json", If_None_Match='"9"')
talk("somebody forgets the version", "PUT", '{"phone":"4010","leave_at":"baker"}')
