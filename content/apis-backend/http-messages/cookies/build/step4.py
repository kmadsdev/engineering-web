# Step 4: who sent you? The jar looks at where a request comes from. Run: python3 step4.py
import step2
import step3


def site(host):
    """dash.orchard.example -> orchard.example: the public suffix and one name more"""
    parts = host.split(".")
    for i in range(1, len(parts)):
        if ".".join(parts[i:]) in step2.SUFFIXES:
            return ".".join(parts[i - 1:])
    return host


class Jar(step3.Jar):
    def check(self, cookie, rules, at):
        cookie["same_site"] = rules.get("samesite", "").lower()
        if cookie["same_site"] not in ("strict", "none"):
            cookie["same_site"] = "lax"                      # Chromium's default since 2020
        if cookie["same_site"] == "none" and "secure" not in rules:
            return "refused: SameSite=None needs Secure"
        return super().check(cookie, rules, at)

    def travels(self, cookie, at, sent_by=None, method="GET", new_page=True, **request):
        """sent_by: the host of the page that causes the request, None if a person typed the address"""
        if sent_by and site(sent_by) != site(at.hostname) and cookie["same_site"] != "none":
            looking = new_page and method == "GET"
            if cookie["same_site"] == "strict" or not looking:
                return False
        return super().travels(cookie, at, **request)


REQUESTS = [   # what happens, and what the browser knows about the request
    ("Sami clicks inside the dashboard", "GET", "/orders", dict(sent_by="dash.orchard.example")),
    ("a link in his web mail", "GET", "/orders/7", dict(sent_by="mail.example")),
    ("a form that sends itself", "POST", "/supplies", dict(sent_by="win-balloons.example", method="POST")),
    ("a picture on a strange page", "GET", "/logo.png", dict(sent_by="win-balloons.example", new_page=False)),
    ("a script on a strange page", "POST", "/supplies",
     dict(sent_by="win-balloons.example", method="POST", new_page=False)),
    ("a form on a neighbor's shop", "POST", "/supplies", dict(sent_by="candles.orchard.example", method="POST")),
]


def filled():
    jar = Jar()
    for name in ("Strict", "Lax", "None"):
        jar.store("https://dash.orchard.example/login", f"{name}=8131; Path=/; Secure; SameSite={name}; Max-Age=43200")
    return jar


if __name__ == "__main__":
    jar = filled()
    print(f"{'what happens':34s}{'request':18s}{'Strict':8s}{'Lax':8s}None")
    for what, method, path, request in REQUESTS:
        sent = jar.header("https://dash.orchard.example" + path, **request)
        row = ["yes" if name + "=" in sent else "-" for name in ("Strict", "Lax", "None")]
        print(f"{what:34s}{method + ' ' + path:18s}{row[0]:8s}{row[1]:8s}{row[2]}")
    print("\nNone without Secure:", jar.store("https://dash.orchard.example/", "x=1; SameSite=None"))
    assert "Lax" not in jar.header("https://dash.orchard.example/supplies", **REQUESTS[2][3])
    assert "Strict" in jar.header("https://dash.orchard.example/supplies", **REQUESTS[5][3])
