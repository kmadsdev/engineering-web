# Step 3: a sixth reader. checkout, the tape and the five others stay as they are.
from step2 import Reader, publish, readers, says

fraud = Reader("fraud", "Payments", says("fraud", "looks at"))

if __name__ == "__main__":
    for order in (8412907, 8412908, 8412909):
        publish("OrderPlaced", order, customer=88213, cents=7900)
    print("Three orders later somebody has an idea. The new reader begins at", fraud.bookmark())
    fraud.run()
    print("Lines changed in publish() and in the five readers: 0")
