# Step 2: which host, which path? Only matching cookies travel. Run: python3 step2.py
from urllib.parse import urlsplit

import step1

# The real list has thousands of rules. If none fits, the last part counts, as in "example".
SUFFIXES = {"example", "com", "co.uk", "github.io"}


def domain_match(host, domain):
    return host == domain or host.endswith("." + domain)


def path_match(path, rule):
    return path == rule or path.startswith(rule if rule.endswith("/") else rule + "/")


class Jar(step1.Jar):
    def store(self, url, line):
        name, value, rules = step1.parse(line)
        at = urlsplit(url)
        domain = rules.get("domain", "").lower().removeprefix(".") if "domain" in rules else ""
        if domain in SUFFIXES and domain != at.hostname:
            return f"refused: {domain} is a public suffix"
        if domain and not domain_match(at.hostname, domain):
            return f"refused: {at.hostname} isn't part of {domain}"
        path = rules.get("path", "")
        if not path.startswith("/"):                         # no Path: the folder of the page
            path = at.path[:at.path.rfind("/")] or "/"
        cookie = {"name": name, "value": value, "domain": domain or at.hostname,
                  "host_only": not domain, "path": path}
        return self.check(cookie, rules, at) or self.keep(cookie)

    def check(self, cookie, rules, at):
        """a reason to refuse the cookie, or None. Steps 3 and 4 add reasons"""

    def keep(self, cookie):
        key = cookie["name"], cookie["domain"], cookie["host_only"], cookie["path"]
        self.cookies[key] = cookie                           # same key: overwritten, keeps its place
        return "stored"

    def travels(self, cookie, at, **request):
        same_host = at.hostname == cookie["domain"]
        host_fits = same_host or (not cookie["host_only"] and domain_match(at.hostname, cookie["domain"]))
        return host_fits and path_match(at.path or "/", cookie["path"])

    def header(self, url, **request):
        at = urlsplit(url)
        fitting = [c for c in self.cookies.values() if self.travels(c, at, **request)]
        fitting.sort(key=lambda c: -len(c["path"]))          # longest path first, then the oldest
        return "; ".join(f"{c['name']}={c['value']}" for c in fitting) or "(none)"


if __name__ == "__main__":
    jar = Jar()
    login = "https://dash.orchard.example/login"
    print("session :", jar.store(login, "session=8131; Path=/"))
    print("lang    :", jar.store(login, "lang=en; Path=/; Domain=orchard.example"))
    print("draft   :", jar.store(login, "draft=7; Path=/orders"))
    print("all     :", jar.store(login, "all=1; Domain=example"))
    print("other   :", jar.store(login, "other=1; Domain=win-balloons.example"))
    print()
    for url in ("https://dash.orchard.example/orders/7", "https://dash.orchard.example/ordersheet",
                "https://candles.orchard.example/", "https://win-balloons.example/"):
        print(f"{url:41s} {jar.header(url)}")
    assert jar.header("https://dash.orchard.example/orders/7") == "draft=7; session=8131; lang=en"
    assert jar.header("https://win-balloons.example/") == "(none)"
