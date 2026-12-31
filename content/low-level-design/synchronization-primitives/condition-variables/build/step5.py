# Step 5 at work: one egg after 0.3 s, two children who wait at most 0.1 s and 2 s.
import threading, time
from patient import PatientNest

nest, results = PatientNest(), {}

def child(name, patience):
    results[name] = nest.take(patience)

children = [threading.Thread(target=child, args=who) for who in (("Minh", 0.1), ("Linh", 2))]
for thread in children:
    thread.start()
children[0].join()                                # Minh's time is up
print("Minh got", results["Minh"], "and the board has", len(nest.egg_there.board), "tag")
time.sleep(0.2)
nest.put("an egg")
children[1].join()
print("Linh got", results["Linh"], "and the board has", len(nest.egg_there.board), "tags")
