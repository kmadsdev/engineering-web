# How many classes of Python's own library can stand in, if the interface asks for more and more methods?
import importlib, sys
MODULES = """array bz2 codecs collections ctypes dbm dbm.dumb email.message fileinput gzip http.client io lzma mailbox
mmap multiprocessing.connection os queue shelve socket sqlite3 ssl tarfile tempfile urllib.response wave weakref
xml.dom.minidom zipfile""".split()
STEPS = [["read"], ["close"], ["write"], ["seek", "tell"], ["readline", "flush"], ["truncate", "fileno", "isatty"]]
found = set()
for name in MODULES:
    module = importlib.import_module(name)
    found |= {v for v in vars(module).values() if isinstance(v, type) and v.__module__.split(".")[0] in sys.stdlib_module_names | {"_io"}}
print(f"Python {sys.version_info[0]}.{sys.version_info[1]}, {len(found)} classes from {len(MODULES)} modules")
asked = []
for step in STEPS:
    asked += step
    fit = [c.__name__ for c in found if all(callable(getattr(c, m, None)) for m in asked)]
    print(f"{len(asked):2} methods, + {', '.join(step):25}{len(fit):4} classes fit")
