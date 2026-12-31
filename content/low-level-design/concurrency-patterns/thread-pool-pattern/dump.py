# Looks into a pool that waits for itself, with the JDK's own tool jstack. Run: python3 dump.py
import os
import re
import subprocess
import jrun

stuck = subprocess.Popen([jrun.java(), "Nested.java", "stay"], cwd=jrun.HERE, stdout=subprocess.PIPE, text=True)
try:
    assert stuck.stdout.readline().strip() == "stuck"
    tool = os.path.join(os.path.dirname(jrun.java()), "jstack")
    text = subprocess.run([tool, str(stuck.pid)], capture_output=True, text=True, timeout=30).stdout
finally:
    stuck.kill()
    stuck.wait()
threads = [part for part in text.split("\n\n") if re.match(r'"pool-1-thread-', part)]
one = next(part for part in threads if part.startswith('"pool-1-thread-1"'))
for line in one.splitlines():
    line = re.sub(r" (prio|os_prio|cpu|elapsed|tid|nid|allocated|defined_classes)=\S+|#\d+ |\[\d+\]|  \[0x\w+\]|<0x\w+> ", "", line)
    line = re.sub(r"Lambda/0x\w+", "Lambda", line)
    print(re.sub(r"\(java\.base@[\d.]+", "(java.base", line).rstrip())
same = sum("FutureTask.get" in part and "Nested.lambda" in part for part in threads)
print(f"\nthreads of the pool: {len(threads)}, of them waiting in FutureTask.get called by a task: {same}")
print(f"deadlocks that jstack reports: {text.count('Java-level deadlock')}")
