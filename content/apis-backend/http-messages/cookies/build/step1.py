# Step 1: a jar that keeps a name and a value, and shows them to everybody. Run: python3 step1.py


def parse(line):
    """'session=8131; Path=/; Secure' -> name, value, and the rules in lower case"""
    pair, *rest = line.split(";")
    name, _, value = pair.partition("=")
    rules = {}
    for part in rest:
        key, _, setting = part.partition("=")
        rules[key.strip().lower()] = setting.strip()
    return name.strip(), value.strip(), rules


class Jar:
    def __init__(self):
        self.cookies = {}

    def store(self, url, line):
        name, value, rules = parse(line)
        self.cookies[name] = {"name": name, "value": value}
        return "stored"

    def header(self, url):
        return "; ".join(f"{c['name']}={c['value']}" for c in self.cookies.values())


if __name__ == "__main__":
    print(parse("session=8131; Path=/; Secure; HttpOnly"))
    jar = Jar()
    jar.store("https://dash.orchard.example/login", "session=8131; Path=/; Secure; HttpOnly")
    jar.store("https://dash.orchard.example/login", "lang=en")
    print("to the dashboard :", jar.header("https://dash.orchard.example/orders"))
    print("to a stranger    :", jar.header("https://win-balloons.example/"))
