# Exercise 3: a server that doesn't guess between two cookies of one name. Run: python3 ex3.py


def session_of(header, name="session"):
    values = [part.split("=", 1)[1] for part in header.split("; ") if part.startswith(name + "=")]
    return values[0] if len(values) == 1 else None


def clean_up(path, name="session", domain="orchard.example"):
    """one deletion for each folder of the path, because the server can't see which one it was"""
    parts = [p for p in path.split("/") if p]
    folders = ["/"] + ["/" + "/".join(parts[:i]) for i in range(1, len(parts) + 1)]
    folders += [folder + "/" for folder in folders[1:]]                    # "/supplies/" is another path
    return [f"{name}=; Max-Age=0; Path={folder}; Domain={domain}; Secure" for folder in folders]


if __name__ == "__main__":
    from breakit import DASH, SHOP
    from step4 import Jar
    for line in clean_up("/supplies/12"):
        print("Set-Cookie:", line)
    for planted in ("/", "/supplies", "/supplies/", "/supplies/12"):
        jar = Jar()
        jar.store(DASH, "session=8131; Path=/; Secure; HttpOnly")
        jar.store(SHOP, f"session=6666; Path={planted}; Domain=orchard.example")
        before = jar.header(DASH + "supplies/12")
        for line in clean_up("/supplies/12"):
            jar.store(DASH + "supplies/12", line)
        after = jar.header(DASH + "supplies/12")
        print(f"{planted:13s} before: {before} -> {session_of(before)}   after: {after} -> {session_of(after)}")
        assert session_of(before) is None and session_of(after) == "8131"
