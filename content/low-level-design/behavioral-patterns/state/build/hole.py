# hole.py: takes the square OPENING + close out of each version, and asks who notices it, and when.
# hole.py reset: takes out the line that sets the count of failed tries back to 0.
import pathlib, sys, tempfile, types
import java, check_all

HERE = pathlib.Path(__file__).resolve().parent

def cut(text, old, new=""):
    assert text.count(old) == 1, (text.count(old), old)
    return text.replace(old, new)

def load(text):
    module = types.ModuleType("changed")
    exec(compile(text, "changed", "exec"), module.__dict__)
    return module

def notice(name, text, machine):
    """start: the program refuses to begin. test: the 30 squares find it. night: only the event itself."""
    try:
        module = load(text)
    except (TypeError, ValueError) as error:
        return print(f"{name:26} at the start    {error}")
    wrong = check_all.wrong_squares(lambda rows: check_all.answers(lambda: machine(module), rows))
    assert [w[:2] for w in wrong] == [("OPENING", "close")]
    print(f"{name:26} only in a test  got {wrong[0][2].strip()!r} instead of 'CLOSING say bye'")

def squares():
    one, two, three = ((HERE / f"step{n}.py").read_text() for n in (1, 2, 3))
    notice("letter", cut(one, '''            if self.state == "OPENING":
                self.state = "CLOSING"
                return "say bye"
            elif self.state == "OPEN":
                self.state = "CLOSING"''', '''            if self.state == "OPEN":
                self.state = "CLOSING"'''), lambda m: m.Letter())
    notice("table, square empty", cut(two, "CLOSING/bye ", " "), lambda m: m.Fridge(m.TABLE))
    notice("table, a dot by mistake", cut(two, "CLOSING/bye ", ". "), lambda m: m.Fridge(m.TABLE))
    no_close = cut(three, '    def close(self): return Closing(), "say bye"\n')
    notice("cards, checked at start", no_close, lambda m: m.Cards())
    kind = no_close[no_close.index("    @abstractmethod\n    def open"):no_close.index("def stay")]
    kind = cut(no_close, kind, "    def stay(self): return self, ''\n    open = ready = close = lost = bye = timer = stay\n\n")
    notice("cards, the parent answers", kind, lambda m: m.Cards())
    with tempfile.TemporaryDirectory() as folder:
        said = java.compile_java(cut(java.source(), '                case CLOSE -> new Step(new Closing(), "say bye");\n'), folder)
        assert said.count("error:") == 1
        print(f"{'types':26} by the compiler")
        print(said.rstrip())

def reset():
    text = cut((HERE / "step1.py").read_text(), 'self.state, self.failed = "OPEN", 0', 'self.state = "OPEN"')
    run = lambda rows: check_all.answers(load(text).Letter, rows)
    print(f"squares wrong: {len(check_all.wrong_squares(run))} of 30")
    wrong = [row for row, a, b in zip(check_all.ROWS, run(check_all.ROWS), check_all.answers(check_all.Letter, check_all.ROWS)) if a != b]
    print(f"rows wrong: {len(wrong)} of {len(check_all.ROWS):,}")
    for row in wrong:
        print(f"  {row}: {check_all.last(run([row])[0])}")

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["reset"]):
        sys.exit("python3 hole.py, or python3 hole.py reset")
    reset() if sys.argv[1:] else squares()
