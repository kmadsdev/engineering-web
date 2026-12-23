# Answers to the exercises. Run: python3 answers.py 2   or 3, 4
import os, sqlite3, sys, tempfile, threading
from hall import Hall, careful

def overtaken(hall):                       # exercise 2: "give it back" arrives before "reserve"
    kettle = {"item": "kettle", "quantity": 1}
    print("release first:", hall.call("stock", "/release", 8001, kettle))
    print("reserve late: ", hall.call("stock", "/reserve", 8001, kettle)); hall.show()

def crowd(hall):                           # exercise 3: twelve families want the last ten kettles
    got = []
    def family(n): got.append(hall.call("stock", "/reserve", n, {"item": "kettle", "quantity": 1}, timeout=5)[0])
    threads = [threading.Thread(target=family, args=(n,)) for n in range(12)]
    [t.start() for t in threads]; [t.join() for t in threads]
    print("answers:", sorted(got)); hall.show()

def question(hall):                        # exercise 4: which kettles were sold for how much? Two databases, joined by hand
    careful(hall, 1); careful(hall, 2)
    paid = dict(sqlite3.connect(os.path.join(hall.folder, "payments.db")).execute("SELECT key, cents FROM payments"))
    orders = hall.orders.execute("SELECT order_id, state FROM orders").fetchall()
    print("joined in the program:", [(n, state, paid.get(str(n))) for n, state in orders])
    hall.orders.execute("INSERT INTO orders VALUES (3, 'PENDING')")
    print("an order in between:  ", [(n, s, paid.get(str(n))) for n, s in hall.orders.execute("SELECT * FROM orders")])

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        hall = Hall(folder); answer = {"2": overtaken, "3": crowd, "4": question}[sys.argv[1]]
        answer(hall); hall.end()
