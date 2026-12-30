# Step 3: encrypted only, hidden from scripts, an end, and names that promise. Run: python3 step3.py
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit

import step2

DAY = 86_400


class Jar(step2.Jar):
    now = 0                                                  # the clock, in seconds since 1970

    def check(self, cookie, rules, at):
        cookie["secure"] = "secure" in rules
        cookie["http_only"] = "httponly" in rules
        if cookie["secure"] and at.scheme != "https":
            return "refused: Secure, but the connection isn't encrypted"
        prefix = cookie["name"].lower()
        if prefix.startswith(("__secure-", "__host-")) and not cookie["secure"]:
            return "refused: this name needs Secure"
        if prefix.startswith("__host-") and not (cookie["host_only"] and rules.get("path") == "/"):
            return "refused: __Host- needs Path=/ and no Domain"
        cookie["ends"] = None                                # None: until the browser closes
        if rules.get("max-age", "").removeprefix("-").isdecimal():   # Max-Age wins over Expires
            cookie["ends"] = self.now + min(int(rules["max-age"]), 400 * DAY)
        elif "expires" in rules:
            try:
                end = parsedate_to_datetime(rules["expires"]).timestamp()
                cookie["ends"] = min(end, self.now + 400 * DAY)
            except (TypeError, ValueError):                  # not a date: as if Expires weren't there
                pass

    def keep(self, cookie):
        super().keep(cookie)
        before = len(self.cookies)
        self.sweep()
        return "stored" if len(self.cookies) == before else "deleted"

    def sweep(self):
        self.cookies = {k: c for k, c in self.cookies.items() if c["ends"] is None or c["ends"] > self.now}

    def travels(self, cookie, at, script=False, **request):
        if cookie["secure"] and at.scheme != "https" or cookie["http_only"] and script:
            return False
        return super().travels(cookie, at, **request)

    def header(self, url, **request):
        self.sweep()
        return super().header(url, **request)

    def close(self):
        self.cookies = {k: c for k, c in self.cookies.items() if c["ends"] is not None}


if __name__ == "__main__":
    jar, dash = Jar(), "https://dash.orchard.example/"
    print("over http  :", jar.store("http://dash.orchard.example/", "session=1; Secure"))
    print("wrong name :", jar.store(dash, "__Host-session=1; Secure; Path=/; Domain=orchard.example"))
    print("right      :", jar.store(dash, "__Host-session=8131; Path=/; Secure; HttpOnly; Max-Age=43200"))
    print("lang       :", jar.store(dash, "lang=en; Path=/"))
    print()
    print("https request :", jar.header(dash))
    print("http request  :", jar.header(dash.replace("https", "http")))
    print("a script      :", jar.header(dash, script=True))
    jar.close()
    print("browser closed:", jar.header(dash))
    jar.now = 43_199
    print("after 11:59:59:", jar.header(dash))
    jar.now = 43_200
    print("after 12:00:00:", jar.header(dash))
    assert urlsplit(dash).scheme == "https" and jar.header(dash) == "(none)"
