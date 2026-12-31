# Break it: the paper comes out before the claim is on disk, and the power fails in between.
import os
import subprocess
import sys
import tempfile

import step4
from step1 import all_spots

if __name__ == "__main__":
    if len(sys.argv) == 3:                                 # the gate's program with its two lines in the wrong order
        db, gate = step4.open_garage(sys.argv[1]), int(sys.argv[2])
        taken = {row[0] for row in db.execute("SELECT spot FROM stay")}
        spot = next(name for name, size, permit in all_spots() if size == 1 and not permit and name not in taken)
        print("paper for", spot, flush=True)
        if gate == 0: os._exit(9)                          # the power fails here
        db.execute("INSERT INTO stay (spot, gate, plate, entered, tariff, state) VALUES (?, ?, '', 0, '', 'HELD')", (spot, gate))
    else:
        with tempfile.TemporaryDirectory() as folder:
            for who, gate in (("Thabo", "0"), ("Bilal", "1")):
                run = subprocess.run([sys.executable, __file__, os.path.join(folder, "garage.db"), gate], stdout=subprocess.PIPE, text=True)
                print(f"{who} at gate {gate}: {run.stdout.strip()}")
