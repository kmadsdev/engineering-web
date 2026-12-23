# Step 1: two assistants. Whoever sells also walks to the post office. Run: python3 step1.py   or   step1.py slow
import sys, threading, time
from concurrent.futures import ThreadPoolExecutor

MAIL = 0.8 if "slow" in sys.argv else 0.04             # seconds that the mail server needs for one mail
STAFF, start = ["Selma", "Milo"], time.perf_counter()

def log(text):
    print(f"{(time.perf_counter() - start) * 1000:6,.0f} ms  {threading.current_thread().name:5}  {text}", flush=True)

def hello(): threading.current_thread().name = STAFF.pop()
def stock_and_card(): time.sleep(0.02); time.sleep(0.16)          # these two answers the customer needs
def send_mail(order): time.sleep(MAIL)                            # this one nobody is waiting for

def sell(order, name):
    log(f"{name}, order {order}: hello")
    stock_and_card()
    send_mail(order)
    log(f"{name}, order {order}: thank you, goodbye")

def open_shop(sell):
    threading.current_thread().name = "door"
    with ThreadPoolExecutor(2, initializer=hello) as shop:         # two threads, however many customers come
        for order, name in (7001, "Hanna"), (7002, "Timo"), (7003, "Elif"):
            log(f"{name} comes in")
            shop.submit(sell, order, name)
            time.sleep(0.34)                                       # the next one comes 340 ms later

if __name__ == "__main__": open_shop(sell)
