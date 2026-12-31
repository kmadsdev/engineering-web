# Step 4: a tick after a whole row. How many plants are watered twice?
import step1
from step1 import *

step1.LOG[:] = [(900 + i, 7001 + i) for i in range(40)]   # forty orders now

class Row(Service):
    size = 1
    def run(self):
        start = self.bookmark()
        for offset, order in LOG:
            if offset >= start:
                self.work(offset, order)
                self.here(order, "between")
                if (offset + 1 - LOG[0][0]) % self.size == 0:
                    self.bookmark(offset + 1)

class Row5(Row): size = 5
class Row20(Row): size = 20

def story():
    print("a tick after ...   killed at 7032   killed at 7040")
    for service in (Row, Row5, Row20):
        twice = [2 - play(service, f"{order}:between", show=False) for order in (7032, 7040)]   # 42 - 40 = 2 is right
        print(f"{service.size:3} orders      {twice[0]:6} twice {twice[1]:9} twice")

if __name__ == "__main__":
    main(globals(), story)
