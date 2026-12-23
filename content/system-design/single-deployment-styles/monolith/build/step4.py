"""Step 4: one comment with 20,000 spaces stops the checkout. Then the same program runs twice."""
import os, re, sys, tempfile, threading, time
import step1 as shop
from step3 import Shop, post, start, web

class WithComments(Shop):
    def do_POST(self):
        if self.path != "/comment":
            return super().do_POST()
        text = self.rfile.read(int(self.headers["Content-Length"])).decode()
        self.answer(re.sub(r"\s+$", "", text))  # cut the spaces at the end

def order_during(comment, comment_port, order_port):
    other = threading.Thread(target=post, args=(comment_port, "comment", comment))
    other.start()
    time.sleep(0.1)                             # the comment is being tidied now
    began = time.perf_counter()
    post(order_port, "order")
    took = (time.perf_counter() - began) * 1000
    other.join()
    return took

if __name__ == "__main__" and len(sys.argv) == 3:
    web(sys.argv[2], WithComments)
elif __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        file = os.path.join(folder, "shop.db")
        shop.connect(file).execute("INSERT INTO stock VALUES ('stove', 9)")
        (one, port1), (two, port2) = (start(__file__, "web", file) for _ in range(2))
        post(port1, "order"), post(port2, "order")          # warm up
        bad = "nice stove" + " " * 20_000 + "!"
        print("somebody orders while a comment is tidied          the order takes")
        for title, text, where in (("20 spaces, one program for both", "nice stove" + " " * 20 + "!", port1),
                                   ("20,000 spaces, one program for both", bad, port1),
                                   ("20,000 spaces, comments have their own copy", bad, port2)):
            print(f"{title:48} {order_during(text, where, port1):8,.0f} ms")
        one.kill(), two.kill(), one.wait(), two.wait()
