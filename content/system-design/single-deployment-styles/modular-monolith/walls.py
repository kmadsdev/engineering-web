# The compiler as a wall: orders reaches behind the door of stock. Needs a JDK. Run: python3 walls.py
import os, subprocess, tempfile

JAVA = os.environ.get("JDK", "/opt/homebrew/opt/openjdk@26") + "/bin/"
STOCK = {"stock/module-info.java": "module mare.stock {\n    exports mare.stock;\n}\n",
         "stock/mare/stock/Stock.java": "package mare.stock;\nimport mare.stock.inside.Shelf;\npublic class Stock {\n    public static boolean take(String item) { return Shelf.lower(item); }\n}\n",
         "stock/mare/stock/inside/Shelf.java": "package mare.stock.inside;\npublic class Shelf {\n    private static int pieces = 5;\n    public static boolean lower(String item) { return --pieces >= 0; }\n}\n"}
ORDERS = {"orders/module-info.java": "module mare.orders {\n    requires mare.stock;\n}\n"}
WAYS = {"through the slot": "package mare.orders;\nimport mare.stock.Stock;\npublic class Orders {\n    public static void main(String[] a) {\n        System.out.println(\"taken: \" + Stock.take(\"key rack\"));\n    }\n}\n",
        "past the slot": "package mare.orders;\nimport mare.stock.inside.Shelf;\npublic class Orders {\n    public static void main(String[] a) {\n        System.out.println(\"taken: \" + Shelf.lower(\"key rack\"));\n    }\n}\n",
        "past the slot, at run time": "package mare.orders;\npublic class Orders {\n    public static void main(String[] a) throws Exception {\n        var shelf = Class.forName(\"mare.stock.inside.Shelf\", true, mare.stock.Stock.class.getClassLoader());\n"
                                      "        try { shelf.getMethod(\"lower\", String.class).invoke(null, \"key rack\"); }\n        catch (Exception e) { System.out.println(e); }\n    }\n}\n"}
WAYS["past the slot, on the class path"] = WAYS["past the slot"]

for title, orders in WAYS.items():
    print(f"--- {title}", flush=True)
    old_way = title.endswith("class path")                                        # as before Java 9: orders is no module, stock still has its list
    with tempfile.TemporaryDirectory() as folder:
        for name, text in {**STOCK, **ORDERS, "orders/mare/orders/Orders.java": orders}.items():
            path = os.path.join(folder, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as f:
                f.write(text)
        for module in ("stock", "orders"):                                # first stock, then orders against the finished stock
            sources = [os.path.join(at, f) for at, _, files in os.walk(os.path.join(folder, module)) for f in files if not (old_way and module == "orders" and f == "module-info.java")]
            built = subprocess.run([JAVA + "javac", "-cp" if old_way else "-p", "out/stock", "-d", "out/" + module] + [os.path.relpath(f, folder) for f in sorted(sources)],
                                   cwd=folder, capture_output=True, text=True)
            if built.returncode:
                break
        print(built.stderr.strip(), end="\n" if built.stderr.strip() else "", flush=True)
        if built.returncode == 0:
            both = os.pathsep.join(["out/stock", "out/orders"])
            start = ["-cp", both, "mare.orders.Orders"] if old_way else ["-p", both, "-m", "mare.orders/mare.orders.Orders"]
            print(subprocess.run([JAVA + "java"] + start, cwd=folder, capture_output=True, text=True).stdout.strip())
