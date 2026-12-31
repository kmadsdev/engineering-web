# Compiles slice.cpp with many warnings on and runs it. "cure" makes area() abstract and shows what the compiler says then.
import os, sys, tempfile
from tools import HERE, out, run
if sys.argv[1:] == ["cure"]:
    text = open(os.path.join(HERE, "slice.cpp")).read()
    assert text.count("{ return 0; }") == 1
    with tempfile.TemporaryDirectory() as folder:
        open(folder + "/cured.cpp", "w").write(text.replace("{ return 0; }", "= 0;"))
        errors = [l.split("error: ")[1] for l in out("clang++", "-std=c++17", "-fsyntax-only", folder + "/cured.cpp", ok=False).splitlines() if "error: " in l]
        print("\n".join(dict.fromkeys(errors)))
else:
    with tempfile.TemporaryDirectory() as folder:
        said = out("clang++", "-std=c++17", "-Wall", "-Wextra", "slice.cpp", "-o", folder + "/slice", ok=False)
    print("warnings:", said.count("warning:")); print(run("slice.cpp", flags=["-std=c++17"]), end="")
