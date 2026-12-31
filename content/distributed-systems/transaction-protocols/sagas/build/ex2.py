# Exercise 2: two engines pick up trip 311 at the same moment. One goes on, the other one turns around.
import sqlite3
import tempfile
import step3
import step4

with tempfile.TemporaryDirectory() as folder:
    companies = [step4.Company(folder, name) for name in step3.PLAN]
    first = step3.Saga(folder, 311, companies)
    first.write("trip", "begin")
    for step in "hotel", "card":
        first.call(step, "call", first.companies[step].do)
    engines = [step3.Saga(folder, 311, companies) for _ in range(2)]     # both have read the same log
    for name, engine, turn in ("A", engines[0], False), ("B", engines[1], True):
        try:
            print(f"engine {name}: trip 311 {engine.run(turn)}")
        except sqlite3.IntegrityError as error:
            print(f"engine {name}: stops, {error}")
