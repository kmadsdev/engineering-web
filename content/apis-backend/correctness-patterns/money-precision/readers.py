# The same text in several readers. Run: python3 readers.py, and python3 readers.py text (needs node and jq)
import json, os, subprocess, sys
os.environ["PATH"] += ":/opt/homebrew/bin:/usr/local/bin"      # where Homebrew puts node and jq
def run(*command, text=""):
    return subprocess.run(command, input=text, capture_output=True, text=True, timeout=20).stdout.strip()

if sys.argv[1:] == ["text"]:
    for call in ('parseFloat("1.234,50")', 'Number("1,234.50")', "Math.round(2.5)", "Math.round(3.5)", "Math.round(-2.5)"):
        print(f"Node.js   {call:24} {run('node', '-p', call)}")
    print("Python    round(2.5), (3.5), (-2.5)", *map(round, (2.5, 3.5, -2.5)))
else:
    text = '{"big":9007199254740993,"total":129.90}'
    a = json.loads(text)
    print("text     ", text)
    print("Python   ", a["big"], a["total"], "x 3 =", a["total"] * 3)
    print("Node.js  ", run("node", "-e", 'const a = JSON.parse(require("fs").readFileSync(0)); console.log(a.big, a.total, "x 3 =", a.total * 3)', text=text))
    print("jq       ", run("jq", "-r", '"\\(.big + 0) \\(.total) x 3 = \\(.total * 3)"', text=text))
