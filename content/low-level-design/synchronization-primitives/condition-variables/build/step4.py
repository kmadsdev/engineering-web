# Step 4 at work: your nest, three children, three eggs.
import threading
from nest import Nest

nest, eaten = Nest(), []
children = [threading.Thread(target=lambda: eaten.append(nest.take())) for _ in range(3)]
for child in children:
    child.start()
for egg in ("first", "second", "third"):
    nest.put(egg)
for child in children:
    child.join()
print(len(eaten), "children,", len(set(eaten)), "different eggs, nest:", nest.eggs)
