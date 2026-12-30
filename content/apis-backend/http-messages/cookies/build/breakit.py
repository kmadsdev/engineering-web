# Break the jar, or rather the server that trusts it. Run: python3 breakit.py sibling | flood | delete | copied
import sys
from http.cookies import SimpleCookie

from step4 import Jar

DASH, SHOP = "https://dash.orchard.example/", "https://candles.orchard.example/"


def first(header):                       # how Go, Rack and the npm package "cookie" choose
    return next(p.split("=", 1)[1] for p in header.split("; ") if p.startswith("session="))


def last(header):                        # how Python's own library chooses
    return SimpleCookie(header)["session"].value


def sibling():
    for path in ("/supplies", "/"):
        jar = Jar()
        jar.store(DASH, "session=8131; Path=/; Secure; HttpOnly")
        answer = jar.store(SHOP, f"session=6666; Path={path}; Domain=orchard.example")
        sent = jar.header(DASH + "supplies")
        print(f"shop sets Path={path:9s} {answer}\n  Cookie: {sent}")
        print(f"  a server that takes the first: {first(sent)}, the last: {last(sent)}")
    jar = Jar()
    print("\nwith the name __Host-session:")
    print("  dashboard:", jar.store(DASH, "__Host-session=8131; Path=/; Secure; HttpOnly"))
    print("  shop     :", jar.store(SHOP, "__Host-session=6666; Path=/; Secure; Domain=orchard.example"))
    print("  shop     :", jar.store(SHOP, "__Host-session=6666; Path=/; Secure"), "for its own host")
    print("  Cookie   :", jar.header(DASH + "supplies"))
    assert jar.header(DASH + "supplies") == "__Host-session=8131"


class SmallJar(Jar):
    def keep(self, cookie):                  # Chromium's limit: above 180 for one site, 30 have to go
        answer = super().keep(cookie)
        if len(self.cookies) > 180:
            order = sorted(self.cookies, key=lambda k: self.cookies[k]["secure"])
            for key in order[:30]:           # those without Secure first, then the oldest
                del self.cookies[key]
        return answer


def flood():
    for name, secure in (("session", ""), ("session", "; Secure"), ("__Host-session", "; Secure")):
        jar = SmallJar()
        jar.store(DASH, f"{name}=8131; Path=/; Secure; HttpOnly")
        for end in ("", "; Max-Age=0"):      # fill the jar, then take everything out again
            for i in range(180):
                jar.store(SHOP, f"c{i}=x; Path=/{secure}; Domain=orchard.example{end}")
        print(f"{name}, flood {'with' if secure else 'without'} Secure: {jar.header(DASH)} is left")
        print("  the shop plants its own:", jar.store(SHOP, f"{name}=6666; Path=/; Secure; Domain=orchard.example"))
        print("  Cookie:", jar.header(DASH))
    assert jar.header(DASH) == "(none)"


def delete():
    jar = Jar()
    jar.store(DASH, "session=8131; Path=/; Domain=orchard.example; Secure")
    for line in ("session=; Max-Age=0", "session=; Max-Age=0; Path=/",
                 "session=; Max-Age=0; Path=/supplies; Domain=orchard.example",
                 "session=; Max-Age=0; Path=/; Domain=orchard.example"):
        jar.store(DASH + "account/logout", line)
        print(f"{line:61s} -> {jar.header(DASH)}")
    assert jar.header(DASH) == "(none)"


def copied():
    book = {"8131": "Sami"}              # the server's session store
    ask = lambda header: book.get(header.partition("=")[2], "401 who are you?")
    sami, copycat = Jar(), Jar()
    sami.store(DASH, "session=8131; Path=/; Secure")
    copycat.store(DASH, "session=8131; Path=/; Secure")
    print("Sami    :", ask(sami.header(DASH)))
    print("copycat :", ask(copycat.header(DASH)))
    sami.store(DASH, "session=; Max-Age=0; Path=/")
    print("the browser deletes the cookie, the book stays as it is")
    print("Sami    :", ask(sami.header(DASH)))
    print("copycat :", ask(copycat.header(DASH)))
    del book["8131"]
    print("the server strikes 8131 from the book")
    print("copycat :", ask(copycat.header(DASH)))
    assert ask(copycat.header(DASH)).startswith("401")


if __name__ == "__main__":
    {"sibling": sibling, "flood": flood, "delete": delete, "copied": copied}[sys.argv[1]]()
