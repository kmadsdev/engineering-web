# Exercise 3: wait a little, then hand out the slip. Run: python3 answer3.py   and   python3 answer3.py slow
from step3 import *

def sell(order, name, patience=0.09):
    stock_and_card()
    write_down(order, name)
    until, db, receipt = time.perf_counter() + patience, book(), "pending"
    while receipt == "pending" and time.perf_counter() < until:
        time.sleep(0.01)
        receipt = db.execute("SELECT receipt FROM orders WHERE id = ?", (order,)).fetchone()[0]
    log(f"{name}: {'200' if receipt == 'sent' else '202'}, receipt {receipt}")

threading.current_thread().name = "Milo"
threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
sell(7001, "Hanna")
wait_until_done()
