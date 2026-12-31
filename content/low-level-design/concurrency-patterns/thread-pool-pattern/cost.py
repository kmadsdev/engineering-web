# A new thread for each task against a thread that stays, and the memory of 2,000 that wait. Run: python3 cost.py  (starts Cost.java)
import re
import jrun

seen = [dict(line.split() for line in jrun.run(["Cost.java"]).stdout.splitlines()) for _ in range(3)]
def span(key, per):
    low, high = (f"{f(float(s[key]) / per for s in seen):.0f}" for f in (min, max))
    return f"{low} to {high}"


print("3 runs, the middle one of 3,000 tries each")
print(f"start a thread, let it do nothing, wait for its end    {span('fresh', 1000)} us")
print(f"hand nothing to a thread that's there, wait for it     {span('kept', 1000)} us")
memory = sorted(float(s['memory']) for s in seen)[1]
print(f"memory in use for each of 2,000 threads that wait      {memory:.0f} KB")
flags = jrun.run(["-XX:+PrintFlagsFinal", "-version"]).stdout
print(f"addresses set aside for each thread's stack            {int(re.search(r' ThreadStackSize *= *([0-9]+)', flags).group(1)):,} KB")
