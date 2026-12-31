# Step 3: worker A is killed in the middle of receipt 7001.
import time
from step2 import run

def kill_a(a, start):
    time.sleep(start + 0.100 - time.time())
    a.kill()                                          # like pulling the plug: A can't run another line
    print(f"{1000 * (time.time() - start):5.0f} ms  A is dead", flush=True)

if __name__ == "__main__":
    run(["7001", "7002"], 3, meanwhile=kill_a)
