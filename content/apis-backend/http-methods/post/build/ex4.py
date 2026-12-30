"""Exercise 4: the page brings its own number. Run: python3 ex4.py"""
import contextlib, html, http.client, io, re, secrets, threading
from step1 import REPRINT, send
from step3 import PAGE, AnswersWithRedirect, Browser
from step4 import KnowsNumbers, shop_that_loses


class NumberedPage(AnswersWithRedirect, KnowsNumbers):    # the redirect of step 3, the book of step 4
    def page(self, status, title):
        hidden = f'<input type="hidden" name="mine" value="{secrets.token_hex(8)}">'
        self.answer(status, (PAGE % html.escape(title)).replace("<button>", hidden + "<button>"), **{"Content-Type": "text/html; charset=utf-8"})


class Tab(Browser):
    def __init__(self, shop):
        super().__init__(shop)
        self.mine = re.search(r'name="mine" value="(\w+)"', fetch(shop)).group(1)     # made when the page was opened

    def press_send(self):
        self.open("POST", "/orders", REPRINT + "&mine=" + self.mine)


def fetch(shop):
    line = http.client.HTTPConnection("127.0.0.1", shop.server_port, timeout=10)
    line.request("GET", "/")
    page = line.getresponse().read().decode()
    line.close()
    return page


def press(tabs):
    presses = [threading.Thread(target=tab.press_send) for tab in tabs]
    [p.start() for p in presses], [p.join() for p in presses]


for name, tabs_open, presses, expected in (("one page, pressed twice", 1, 2, 1), ("two tabs, pressed once each", 2, 1, 2)):
    shop = shop_that_loses(NumberedPage, lose=0)
    tabs = [Tab(shop) for _ in range(tabs_open)]
    with contextlib.redirect_stdout(io.StringIO()):          # two threads would mix their lines
        press(tabs * presses)
    print(f"{name}: {len(shop.orders)} order(s)")
    assert len(shop.orders) == expected
