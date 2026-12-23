# Step 2: the Sunday round. Looks for crossed borders in all files of a shop. Run: python3 check.py [folder]
import ast, os, re, sys

MAY_ASK = {"orders": {"stock", "shipping"}, "stock": set(), "shipping": set()}
SQL = re.compile(r"\s*(SELECT|INSERT|UPDATE|DELETE|REPLACE|CREATE|ALTER|DROP|WITH)\b", re.I)
TABLE = re.compile(r'\b(' + "|".join(MAY_ASK) + r')"?\."?(\w+|\?)', re.I)          # also "stock".items and STOCK.ITEMS

def imports(tree, package):
    """(line, full name) of everything that this file imports"""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for name in node.names:
                yield node.lineno, name.name
        elif isinstance(node, ast.ImportFrom):
            home = package[:len(package) - node.level + 1] if node.level else []     # from . import x
            start = ".".join(home + ([node.module] if node.module else []))
            for name in node.names:
                yield node.lineno, start + "." + name.name

def past_the_slot(tree, rooms):
    """(line, room) wherever code writes stock.inside instead of a function of the slot"""
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr == "inside":
            room = getattr(node.value, "attr", getattr(node.value, "id", None))      # shop.stock.inside or stock.inside
            if room in rooms:
                yield node.lineno, room

def texts(tree):
    """(line, text) of each piece of text. In f"SELECT {x} FROM y" a ? stands for {x}"""
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            yield node.lineno, node.value
        elif isinstance(node, ast.JoinedStr):
            yield node.lineno, "".join(str(part.value) if isinstance(part, ast.Constant) else "?" for part in node.values)

def crossings(root, may_ask=MAY_ASK):
    """(file, line, kind, from, to, what) for each crossed border"""
    found = []
    for folder, _, files in os.walk(os.path.join(root, "shop")):
        for file in sorted(f for f in files if f.endswith(".py")):
            path = os.path.relpath(os.path.join(folder, file), root)
            package = path.split(os.sep)[:-1]
            if len(package) < 2:
                continue                                                             # the house itself belongs to no room
            me = package[1]
            with open(os.path.join(root, path), encoding="utf-8") as text:
                tree = ast.parse(text.read())
            for line, name in imports(tree, package):
                part = name.split(".")
                if part[0] != "shop" or len(part) < 2 or part[1] == me or part[1] not in may_ask:
                    continue
                if part[1] not in may_ask[me]:
                    found.append((path, line, "not allowed", me, part[1], name))
                if part[2:3] == ["inside"]:
                    found.append((path, line, "past the slot", me, part[1], name))
            for line, room in past_the_slot(tree, set(may_ask) - {me}):
                found.append((path, line, "past the slot", me, room, room + ".inside"))
            for line, text in texts(tree):
                if SQL.match(text):
                    for owner, table in TABLE.findall(text):
                        if owner.lower() != me:
                            found.append((path, line, "foreign table", me, owner.lower(), f"{owner}.{table}"))
    return sorted(set(found))

def report(found):
    for path, line, kind, me, other, what in found:
        print(f"{path}:{line}: {kind}: {me} touches {what}, which belongs to {other}")
    print(f"{len(found)} crossed border{'s' if len(found) > 1 else ''}" if found else "All rooms clean.")
    return 1 if found else 0

if __name__ == "__main__":
    sys.exit(report(crossings(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))))
