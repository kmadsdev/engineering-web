# Four real programs get the same eight orders. The job: total + 500 for the parcel. Run: python3 real.py
# Needs swift and node. Swift comes with Apple's command line tools.
import enum, json, os, shutil, sqlite3, subprocess, sys, tempfile
def order(**new):
    o = dict(id="ord_7Q2M9KX4", status="paid", total=12990); o.update(new)
    return json.dumps({k: v for k, v in o.items() if v != "gone"})
CASES = [("an unknown key", order(channel="app")), ("status partially_paid", order(status="partially_paid")),
         ("total is missing", order(total="gone")), ("total is null", order(total=None)), ('total "12990"', order(total="12990")),
         ("total 12990.0", order(total=12990.0)), ("total 9007199254740993", order(total=9007199254740993)),
         ("id of 20 characters", order(id="ord_7Q2M9KX4W3N8P5HD"))]
SWIFT = '''import Foundation
enum Status: String, Codable { case open, paid }
struct Order: Codable { let id: String; let status: Status; let total: Int }
while let line = readLine() {
  do { let o = try JSONDecoder().decode(Order.self, from: Data(line.utf8)); print(o.total + 500, o.status, o.id.count) }
  catch DecodingError.keyNotFound { print("error: key not found") }
  catch DecodingError.valueNotFound { print("error: value not found") }
  catch DecodingError.typeMismatch { print("error: type mismatch") }
  catch DecodingError.dataCorrupted { print("error: data corrupted") }
}'''
NODE = '''for (const line of require("fs").readFileSync(0, "utf8").trim().split("\\n")) {
  const o = JSON.parse(line); console.log(o.total + 500, o.status, o.id.length) }'''
class Status(enum.Enum): open = "open"; paid = "paid"
def python(text):
    o = json.loads(text)
    try: return f"{o['total'] + 500} {Status(o['status']).value} {len(o['id'])}"
    except Exception as e: return "error: " + type(e).__name__
db = sqlite3.connect(":memory:"); db.execute("CREATE TABLE orders (id VARCHAR(12), status VARCHAR(8), total INTEGER)")
def sqlite(text):
    db.execute("DELETE FROM orders")
    db.execute("INSERT INTO orders SELECT ?1 ->> 'id', ?1 ->> 'status', ?1 ->> 'total'", [text])
    return " ".join(map(str, db.execute("SELECT total + 500, status, length(id) FROM orders").fetchone()))
if __name__ == "__main__":
    lines = "\n".join(t for _, t in CASES) + "\n"
    env = {k: v for k, v in os.environ.items() if k != "SDKROOT"}     # let swift find its own library
    os.environ["PATH"] = env["PATH"] = os.environ["PATH"] + ":/opt/homebrew/bin:/usr/local/bin"
    missing = [name for name in ("swift", "node") if not shutil.which(name)]
    if missing: sys.exit("real.py needs swift and node. Not found here: " + ", ".join(missing))
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "reader.swift"); open(path, "w").write(SWIFT)
        ask = lambda *cmd: subprocess.run(cmd, input=lines, capture_output=True, text=True, env=env, timeout=60, check=True).stdout.splitlines()
        swift, node = ask("swift", path), ask("node", "-e", NODE)
    print(f"{'':25}{'Swift 6.3':25}{'Node 26':31}{'Python 3':29}SQLite")
    for (name, text), a, b in zip(CASES, swift, node): print(f"{name:25}{a:25}{b:31}{python(text):29}{sqlite(text)}")
