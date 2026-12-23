# Step 3: the runner. It opens two stands and carries an order from one to the next.
# Run: python3 hall.py          all is well        python3 hall.py killed      payments is gone
#      python3 hall.py late     the answer is late python3 hall.py careful     the same, with a repeat
import atexit, http.client, json, os, random, socket, sqlite3, subprocess, sys, tempfile, time
here = os.path.dirname(os.path.abspath(__file__))

def silence(error): return "TimeoutError" if isinstance(error, socket.timeout) else type(error).__name__

class Hall:
    def __init__(self, folder, mood=""):
        self.folder, self.doors, self.port = folder, {}, {}
        for name in ("stock", "payments"): self.open(name, mood if name == "payments" else "")
        self.orders = sqlite3.connect(os.path.join(folder, "orders.db"), isolation_level=None)
        self.orders.execute("CREATE TABLE orders(order_id INT PRIMARY KEY, state TEXT)")
    def open(self, name, mood=""):
        command = [sys.executable, os.path.join(here, "service.py"), name, self.folder] + [mood] * bool(mood)
        self.doors[name] = subprocess.Popen(command, stdout=subprocess.PIPE, text=True)
        atexit.register(self.doors[name].kill)  # if this program falls over, its stands close too
        self.port[name] = int(self.doors[name].stdout.readline())
    def close(self, name): self.doors[name].kill(); self.doors[name].wait(); self.doors[name].stdout.close()
    def end(self):
        for name in self.doors: self.close(name)
        self.orders.close()
    def call(self, name, path, key, body, timeout=0.25):
        line = http.client.HTTPConnection("127.0.0.1", self.port[name], timeout=timeout)
        try:
            line.request("POST", path, json.dumps(body), {"Idempotency-Key": str(key)})
            answer = line.getresponse()
            return answer.status, json.loads(answer.read())
        finally: line.close()
    def state(self, order_id, state): self.orders.execute("INSERT OR REPLACE INTO orders VALUES (?, ?)", (order_id, state))
    def show(self):
        for file, table in (("orders", "orders"), ("stock", "stock"), ("payments", "payments")):
            db = sqlite3.connect(os.path.join(self.folder, file + ".db"))
            print(f"   {file + '.db':12} {db.execute('SELECT * FROM ' + table).fetchall()}"); db.close()

def naive(hall, order_id):
    hall.state(order_id, "PENDING")
    try:
        for name, path, body in (("stock", "/reserve", {"item": "kettle", "quantity": 1}),
                                 ("payments", "/charge", {"cents": 1990})):
            status, answer = hall.call(name, path, order_id, body)
            if status != 200: return f"{name} says {status}, {answer}"
        hall.state(order_id, "PAID"); return "PAID"
    except OSError as error: return f"no answer ({silence(error)})"

STEPS = (("stock", "/reserve", {"item": "kettle", "quantity": 1}), ("payments", "/charge", {"cents": 1990}))

def cancel(hall, order_id, why):           # CANCELING comes first: whoever finds it goes on here and never asks the bank again
    hall.state(order_id, "CANCELING"); hall.call("stock", "/release", order_id, STEPS[0][2])
    hall.state(order_id, "CANCELED"); return f"CANCELED, {why}"

def carry(hall, order_id, tries=3):        # may start again from the beginning: with the same key, repeats change nothing
    for name, path, body in STEPS:
        for attempt in range(1, tries + 1):
            try: status, answer = hall.call(name, path, order_id, body)
            except OSError as error: status, answer = None, silence(error)
            if status == 200 and answer.get("reserved", True): break
            if status in (200, 402, 409):  # a clear no: given back already, refused, sold out. The rest is no answer at all
                return cancel(hall, order_id, f"{name} says {status}, {answer.get('error', answer)}")
            print(f"   {name}, attempt {attempt}: {status or ''}{answer}")
            if attempt < tries: time.sleep(random.uniform(0, 0.05 * 2 ** attempt))
        else: hall.state(order_id, "UNKNOWN"); return "UNKNOWN, somebody has to ask again"
    hall.state(order_id, "PAID"); return f"PAID at attempt {attempt}, {answer}"

def careful(hall, order_id): hall.state(order_id, "PENDING"); return carry(hall, order_id)

if __name__ == "__main__":
    mood = sys.argv[1] if len(sys.argv) > 1 else ""
    with tempfile.TemporaryDirectory() as folder:
        hall = Hall(folder, "late" if mood in ("late", "careful") else "")
        if mood == "killed": hall.close("payments")
        print("order 8001:", (careful if mood == "careful" else naive)(hall, 8001)); hall.show()
        hall.end()
