# Lets Python say where each thread stands. Run: python3 stacks.py
import faulthandler, re, tempfile, threading
from step1 import Account, move, run

a17, a42, met = Account(17, 100), Account(42, 100), threading.Barrier(2)
run({"Yusra": lambda me: move(me, a17, a42, 30, met.wait), "Stellan": lambda me: move(me, a42, a17, 50, met.wait)}, limit=1)
with tempfile.TemporaryFile("w+") as file:
    faulthandler.dump_traceback(file, all_threads=True)        # in a real program: faulthandler.register(signal.SIGUSR1)
    file.seek(0)
    for line in file:
        if re.search(r"^Thread|step1\.py", line):
            print(re.sub(r"0x\w+", "0x...", re.sub(r'"/.*/', '"', line.rstrip())))
