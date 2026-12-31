# Seven real Python modules, and what Python says about the circle. python3 circle.py, circle.py later, or circle.py lazy
import subprocess, sys, tempfile
from pathlib import Path

if sys.argv[1:] not in ([], ["later"], ["lazy"]):
    sys.exit("usage: python3 circle.py [later | lazy]")
if sys.argv[1:] == ["lazy"] and sys.version_info < (3, 15):
    sys.exit("lazy imports need Python 3.15")
FILES = {
    "app": "from basket import total\nfrom catalog import price\nfrom email_ import send\nprint('the shop is open, a hat costs', price('hat'))",
    "basket": "from catalog import price\ndef total(items): return sum(price(i) for i in items)",
    "catalog": "from discount import percent\ndef price(item): return 20 * (100 - percent()) // 100",
    "discount": "SHOW\nfrom basket import total\ndef percent(): return 10",
    "email_": "from format_ import bold\nfrom greeting import hello\ndef send(): return bold(hello())",
    "format_": "def bold(text): return '*' + text + '*'",
    "greeting": "from format_ import bold\ndef hello(): return bold('hello')",
}
SHOW = """import sys
def state(name):
    spec = getattr(sys.modules.get(name), '__spec__', None)
    return 'white' if spec is None else 'gray' if getattr(spec, '_initializing', False) else 'black'
print('discount begins:', *[f'{n}={state(n)}' for n in ('basket', 'catalog', 'discount', 'email_')])"""
if sys.argv[1:] == ["later"]:           # the import moves into the function that needs it
    FILES["discount"] = "SHOW\ndef percent():\n    from basket import total\n    return 10"
if sys.argv[1:] == ["lazy"]:            # Python loads the module at the first use of total
    FILES["discount"] = "SHOW\nlazy from basket import total\ndef percent(): return 10"
START = """import traceback
try:
    import app
except ImportError as error:
    for frame in traceback.extract_tb(error.__traceback__)[1:]:
        if 'importlib' not in frame.filename:
            print(f'  {frame.filename.rpartition("/")[2]:12} line {frame.lineno}: {frame.line}')
    print('ImportError:', error.msg.replace(error.path.rpartition('/')[0] + '/', ''))"""
with tempfile.TemporaryDirectory() as folder:
    for name, text in FILES.items():
        Path(folder, name + ".py").write_text(text.replace("SHOW", SHOW) + "\n")
    run = subprocess.run([sys.executable, "-c", START], cwd=folder, capture_output=True, text=True)
print(f"Python {sys.version_info.major}.{sys.version_info.minor}")
print(run.stdout.strip() + run.stderr)
