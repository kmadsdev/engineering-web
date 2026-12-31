# Exercise 1: four histories for a pencil. Which ones can one single sign explain?
from step2 import Op, check, show

W, R = "write", "read"
A = [Op("Reto", 0, 10, W, "closed"), Op("Carla", 2, 4, R, "closed"), Op("Yann", 3, 5, R, "open")]
B = [Op("Reto", 0, 10, W, "closed"), Op("Carla", 2, 4, R, "closed"), Op("Yann", 11, 12, R, "open")]
C = [Op("Reto", 0, 5, W, "closed"), Op("Selma", 1, 6, W, "open"),
     Op("Carla", 7, 8, R, "closed"), Op("Yann", 9, 10, R, "closed")]
D = [Op("Reto", 0, 5, W, "closed"), Op("Selma", 1, 6, W, "open"),
     Op("Carla", 7, 8, R, "closed"), Op("Yann", 9, 10, R, "open")]

for name, history in zip("ABCD", (A, B, C, D)):
    order = check(history)[0]
    print(name + ":", " -> ".join(op.who for op in order) if order else "no order fits")
