# Step 3: the gentle way. The clock runs slower until 1,300 ms are gone. Both clocks hang on the same counter.
from step2 import Machine, wait

if __name__ == "__main__":
    for ppm in (500, 83_333):             # the fastest that ntpd and chronyd go
        for name in ("wall", "mono"):
            m = Machine()
            m.speed = 1 - ppm / 1e6
            true, _ = wait(m, getattr(m, name), 4500)
            print(f"{ppm:6,} ppm slower   waiting on {name}   in truth {true:7,.1f} ms")
        print(f"             gone after {1300 / ppm * 1000:,.1f} s")
