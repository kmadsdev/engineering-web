# Step 4: somebody tidies up what hangs. It carries the order through all steps again, with the same key.
# Run: python3 repair.py opens     payments comes back       python3 repair.py refuses   it comes back, and the bank says no
#      python3 repair.py crashed   the runner fell over right after writing PENDING
#      python3 repair.py halfway   it fell over while canceling: the kettle is back, and the order doesn't say so
import sys, tempfile
from hall import Hall, STEPS, cancel, carry, careful

if __name__ == "__main__":
    mood = sys.argv[1]
    with tempfile.TemporaryDirectory() as folder:
        hall = Hall(folder)
        if mood == "crashed": hall.state(8001, "PENDING"); print("order 8001: written down, and then nothing")
        elif mood == "halfway":
            for path in ("/reserve", "/release"): hall.call("stock", path, 8001, STEPS[0][2])
            hall.state(8001, "CANCELING"); print("order 8001: the kettle is back, and then nothing")
        else: hall.close("payments"); print("order 8001:", careful(hall, 8001))
        hall.show()
        if mood in ("opens", "refuses"): hall.open("payments", "refuse" if mood == "refuses" else "")
        for order_id, state in hall.orders.execute("SELECT * FROM orders WHERE state NOT IN ('PAID', 'CANCELED')").fetchall():
            print("tidied up:", cancel(hall, order_id, "as begun") if state == "CANCELING" else carry(hall, order_id))
        if mood == "refuses": hall.call("stock", "/release", 8001, STEPS[0][2])      # once more, as a nervous network would do
        hall.show(); hall.end()
