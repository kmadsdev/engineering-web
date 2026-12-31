# The check in C: its machine code, the trap of /0, and its time.
# Run: python3 match.py code     or shift, or ubsan, or time     (needs a C compiler)
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
ENV = dict(os.environ, **({"SDKROOT": SDK} if os.path.isdir(SDK) else {}))


def out(*command):
    p = subprocess.run(command, capture_output=True, text=True, env=ENV, timeout=100)
    return p.stdout + p.stderr


with tempfile.TemporaryDirectory() as tmp:
    what, source, program = sys.argv[1], os.path.join(HERE, "match.c"), os.path.join(tmp, "match")
    if what == "code":
        for arch in ("arm64", "x86_64"):
            out("cc", "-O2", "-arch", arch, "-c", source, "-o", program + ".o")
            code = out("objdump", "-d", "--no-show-raw-insn", program + ".o")
            print(f"{arch}:")
            body = code.split("<_ours>:")[1].splitlines()[1:]
            for line in body:
                words = line.split(":", 1)[1].split()
                print("   ", " ".join(words))
                if words[0].startswith("ret"):
                    break
    else:
        extra = ["-fsanitize=undefined"] if what == "ubsan" else []
        problems = out("cc", "-O2", *extra, source, "-o", program)
        if not os.path.exists(program):
            sys.exit(problems)
        text = out(program, *(["time"] if what == "time" else []))
        print("\n".join(l.split("match.c:")[-1] for l in text.strip().splitlines() if "SUMMARY" not in l and (what != "ubsan" or "error" in l)))
