# The slow motion of the page: one wait of 4.5 s inside a small model of Linux's timekeeper. Run: python3 timeline.py
# The names are those of struct timekeeper in Linux 6.18. Seconds. The wall clock is written as time of day.
class Timekeeper:
    def __init__(self):
        self.truth, self.mono, self.offs_real, self.offs_boot, self.ppm = 0.0, 1000.0, 17000.0, 0.0, 0
    def run(self, s): self.truth += s; self.mono += s * (1 + self.ppm / 1e6)
    def step(self, s): self.offs_real += s
    def suspend(self, s): self.truth += s; self.offs_real += s; self.offs_boot += s
    def real(self): return self.mono + self.offs_real
    def boot(self): return self.mono + self.offs_boot

def day(s): return f"{int(s + 1e-6) // 3600:02d}:{int(s + 1e-6) // 60 % 60:02d}:{s % 60:06.3f}"

tk, rows = Timekeeper(), []
def row(what): rows.append((round(tk.truth, 3), what, round(tk.mono, 3), round(tk.offs_real, 3), day(tk.real()), round(tk.boot(), 3)))
row("the wait begins")
end_mono, end_real = tk.mono + 4.5, tk.real() + 4.5
tk.run(3.0); row("just before the step")
tk.step(-1.3); row("the step")
tk.run(1.5); row("the wait on MONOTONIC ends"); assert abs(tk.mono - end_mono) < 1e-6
tk.run(1.3); row("the wait on REALTIME ends"); assert abs(tk.real() - end_real) < 1e-6
tk.run(0.2); tk.ppm = -500; row("slewing begins, -500 ppm")
tk.run(10.0); tk.ppm = 0; row("slewing ends")
tk.suspend(2.0); row("awake again after 2 s of sleep")
assert abs(tk.truth - 18.0) < 1e-6 and abs(tk.boot() - 1017.995) < 1e-6
if __name__ == "__main__":
    print(f"{'truth':>6}  {'':31}{'MONOTONIC':>10}{'offs_real':>11}   {'REALTIME':12}{'BOOTTIME':>9}")
    for t, what, mono, offs, real, boot in rows:
        print(f"{t:6.1f}  {what:31}{mono:10.3f}{offs:11.3f}   {real:12}{boot:9.3f}")
