# Exercise 1: a cookie without SameSite travels with a stranger's POST in its first two minutes. Run: python3 ex1.py
import step4


class Jar(step4.Jar):
    def check(self, cookie, rules, at):
        cookie["default"] = "samesite" not in rules
        cookie["born"] = self.now
        return super().check(cookie, rules, at)

    def travels(self, cookie, at, method="GET", new_page=True, **request):
        if cookie["default"] and new_page and self.now - cookie["born"] <= 120:
            method = "GET"                                   # treated as if it only wanted to look
        return super().travels(cookie, at, method=method, new_page=new_page, **request)


dash, form = "https://dash.orchard.example/", dict(sent_by="win-balloons.example", method="POST")
jar = Jar()
jar.store(dash, "plain=1; Path=/; Secure")
jar.store(dash, "named=1; Path=/; Secure; SameSite=Lax")
for jar.now in (60, 120, 121):
    print(f"{jar.now:3d} s after the login: {jar.header(dash + 'supplies', **form)}")
