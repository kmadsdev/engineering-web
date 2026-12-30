# Exercise 2: a method that the sheet doesn't have. Run: python3 ex2.py
import step1
from step1 import Counter, No, ask, exists, pace, start, who

def method(r): raise No(405, "sheets-are-never-deleted", Allow="GET, PATCH")
def do_DELETE(self): self.need = "write"; self.serve([who, pace, exists, method])
Counter.do_DELETE = do_DELETE

port = start()
for name, order, key in (("Mrs. Duarte", step1.ORDER, "key_duarte"), ("the curious", step1.ORDER, "key_curious")):
    status, headers, answer = ask(port, "DELETE", order, key)
    print(f"{name:12} {status}  Allow: {headers.get('Allow', '-')}")
