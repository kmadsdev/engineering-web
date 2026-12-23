import sys
from urllib.error import URLError
import step4
from step4 import call, child

if len(sys.argv) > 1:
    getattr(step4, sys.argv[1])(*sys.argv[2:])
else:
    hosts = [child("host", 2) for _ in range(3)]
    reception, api = child("control", *[port for _, port in hosts])
    call(api, "/check-in")
    names = ["checkout", "search", "payroll"]
    shops = {n: int(call(api, "/launch", "POST", body=n)[1]) for n in names}
    hosts[0][0].kill(); hosts[0][0].wait()          # the machine under the first two
    for name, port in shops.items():
        try:
            print(call(port, "/")[1])
        except (URLError, OSError):
            print(name, "is gone")
