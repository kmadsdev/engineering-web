"""Steady calls hit a service without a warm sandbox. How many does it build? Run: python3 cold_burst.py"""
import collections, pathlib, sys, threading, time
sys.path.insert(0, str(pathlib.Path(__file__).parent / "build"))
import step1

RATE, SECONDS = 40, 2.0
service, answers, seen = step1.Service(), [], []
def one(i): answers.append((i, service.call({"order": i})))
start, threads = time.perf_counter(), []
for i in range(int(RATE * SECONDS)):
    time.sleep(max(0, start + i / RATE - time.perf_counter()))
    threads.append(threading.Thread(target=one, args=(i,)))
    threads[-1].start()
    if i % 4 == 3:
        seen.append((i / RATE, len(service.all), len(service.all) - len(service.idle)))
for t in threads: t.join()
service.stop()
print("second  built  busy")
for t, built, busy in seen: print(f"{t:6.2f}  {built:5}  {busy:4}")
how = collections.Counter(a["how"] for _, a in answers)
cold = sorted(a["ms"] for _, a in answers if a["how"] == "cold")
warm = sorted(a["ms"] for _, a in answers if a["how"] == "warm")
print(f"cold {how['cold']}, median {cold[len(cold)//2]} ms   warm {how['warm']}, median {warm[len(warm)//2]} ms")
print(f"by formula: {RATE} x {cold[len(cold)//2]/1000:.3f} = {RATE*cold[len(cold)//2]/1000:.1f} built, {RATE} x {warm[len(warm)//2]/1000:.3f} = {RATE*warm[len(warm)//2]/1000:.1f} busy later")
