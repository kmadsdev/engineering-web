# grow.py: a sixth state (FINDING: look up the monitor's address first) and a seventh event (away: the phone goes
# into the pocket) are built into all four versions. The changed versions are tested, then the changed lines are counted.
import difflib, itertools, pathlib, sys, tempfile
import java, check_all
from hole import cut, load

HERE = pathlib.Path(__file__).resolve().parent
FILES = {"letter": "step1.py", "table": "step2.py", "cards": "step3.py", "types": "Connection.java"}

def change(text, *pairs):
    for old, new in pairs:
        text = cut(text, old, new)
    return text

STATE = {
"letter": [
('''                self.state, self.failed = "OPENING", 0
                return "dial"
            elif self.state == "WAITING":
                self.state = "OPENING"
                return "dial"
        elif event == "ready":
''', '''                self.state, self.failed = "FINDING", 0
                return "look up"
            elif self.state == "WAITING":
                self.state = "FINDING"
                return "look up"
        elif event == "ready":
            if self.state == "FINDING":
                self.state = "OPENING"
                return "dial"
'''),
('''            elif self.state == "WAITING":
                self.state = "OFF"
''', '''            elif self.state in ("WAITING", "FINDING"):
                self.state = "OFF"
'''),
('''        elif event == "lost":
            if self.state == "OPENING":''', '''        elif event == "lost":
            if self.state in ("OPENING", "FINDING"):'''),
('''        elif event == "timer":
            if self.state == "OPENING":''', '''        elif event == "timer":
            if self.state in ("OPENING", "FINDING"):'''),
('''            elif self.state == "WAITING":
                self.state = "OPENING"
                return "dial"
            elif self.state == "CLOSING"''', '''            elif self.state == "WAITING":
                self.state = "FINDING"
                return "look up"
            elif self.state == "CLOSING"''')],
"table": [
("OFF      OPENING/dial ", "OFF      FINDING/look "),
("OPENING  .  ", "FINDING  .             OPENING/dial  OFF/stop       WAITING/wait       .             WAITING/wait\nOPENING  .  "),
("WAITING  OPENING/dial  .          OFF/stop          .                  .             OPENING/dial",
 "WAITING  FINDING/look  .          OFF/stop          .                  .             FINDING/look"),
('"busy": "show busy"', '"busy": "show busy", "look": "look up"')],
"cards": [
('return Opening(0), "dial"', 'return Finding(0), "look up"'),
('class Opening(Card):\n', '''class Finding(Card):
    def __init__(self, failed): self.failed = failed
    open = bye = stay
    def ready(self): return Opening(self.failed), "dial"
    def close(self): return Off(), "stop"
    def lost(self):  return Waiting(self.failed + 1), wait_text(self.failed + 1)
    timer = lost

class Opening(Card):
'''),
('return Opening(self.failed), "dial"\n    def close(self): return Off(), "stop"\n    timer = open',
 'return Finding(self.failed), "look up"\n    def close(self): return Off(), "stop"\n    timer = open')],
"types": [
("permits Off, Opening", "permits Off, Finding, Opening"),
("    record Opening(int failed)", "    record Finding(int failed) implements State {}\n    record Opening(int failed)"),
('new Step(new Opening(0), "dial")', 'new Step(new Finding(0), "look up")'),
("            case Opening s -> switch (event) {\n", '''            case Finding s -> switch (event) {
                case READY -> new Step(new Opening(s.failed()), "dial");
                case CLOSE -> new Step(new Off(), "stop");
                case LOST, TIMER -> waiting(s.failed() + 1, "");
                case OPEN, BYE -> stay(s);
            };
            case Opening s -> switch (event) {
'''),
('case OPEN, TIMER -> new Step(new Opening(s.failed()), "dial")', 'case OPEN, TIMER -> new Step(new Finding(s.failed()), "look up")')]}

EVENT = {
"letter": [
('"bye", "timer")', '"bye", "timer", "away")'),
('        return ""\n\n    def wait', '''        elif event == "away":
            if self.state == "OPEN":
                return "sound only"
            elif self.state == "WAITING":
                self.state = "OFF"
                return "stop"
        return ""

    def wait''')],
"table": [("bye           timer\n", "bye           timer         away\n"),
("OFF      OPENING/dial  .          .                 .                  .             .\n",
 "OFF      OPENING/dial  .          .                 .                  .             .             .\n"),
("OFF/busy      WAITING/wait\n", "OFF/busy      WAITING/wait  .\n"),
("OFF/hide      .\n", "OFF/hide      .             OPEN/sound\n"),
("OFF                OFF           OFF\n", "OFF                OFF           OFF           .\n"),
(".             OPENING/dial\n", ".             OPENING/dial  OFF/stop\n"),
('"busy": "show busy"', '"busy": "show busy", "sound": "sound only"')],
"cards": [
("    def timer(self): ...\n", "    def timer(self): ...\n    @abstractmethod\n    def away(self): ...\n"),
("ready = close = lost = bye = timer = stay", "ready = close = lost = bye = timer = away = stay"),
('''    open = stay
    def ready(self): return Open()''', '''    open = away = stay
    def ready(self): return Open()'''),
('    def bye(self):   return Off(), "hide"\n', '    def bye(self):   return Off(), "hide"\n    def away(self):  return self, "sound only"\n'),
("open = ready = close = stay", "open = ready = close = away = stay"),
('    def close(self): return Off(), "stop"\n', '    def close(self): return Off(), "stop"\n    away = close\n')],
"types": [
("BYE, TIMER }", "BYE, TIMER, AWAY }"),
("case READY, CLOSE, LOST, BYE, TIMER -> stay(s)", "case READY, CLOSE, LOST, BYE, TIMER, AWAY -> stay(s)"),
('''                case OPEN -> stay(s);''', '''                case OPEN, AWAY -> stay(s);'''),
('                case OPEN, READY, TIMER -> stay(s);', '                case AWAY -> new Step(s, "sound only");\n                case OPEN, READY, TIMER -> stay(s);'),
("case OPEN, READY, CLOSE -> stay(s)", "case OPEN, READY, CLOSE, AWAY -> stay(s)"),
('case CLOSE -> new Step(new Off(), "stop")', 'case CLOSE, AWAY -> new Step(new Off(), "stop")')]}

def count(old, new):
    """All changed lines, and the edits: each old line that has to change, and each new block. An edit can be forgotten."""
    parts = [o for o in difflib.SequenceMatcher(None, old.splitlines(), new.splitlines(), False).get_opcodes() if o[0] != "equal"]
    rewritten, more = sum(o[2] - o[1] for o in parts), [(o[4] - o[3]) - (o[2] - o[1]) for o in parts]
    return rewritten + sum(m for m in more if m > 0), rewritten + sum(m > 0 for m in more)

def main():
    events = check_all.EVENTS
    for title, changes, names in (("a sixth state", STATE, events), ("a seventh event", EVENT, events + ("away",))):
        rows = [" ".join(r) for n in range(1, 6) for r in itertools.product(names, repeat=n)]
        texts = {name: change((HERE / file).read_text(), *changes[name]) for name, file in FILES.items()}
        with tempfile.TemporaryDirectory() as folder:
            assert not java.compile_java(texts["types"], folder)
            got = {"types": java.run_java(folder, rows)}
            for name, make in (("letter", lambda m: m.Letter()), ("table", lambda m: m.Fridge(m.TABLE)), ("cards", lambda m: m.Cards())):
                module = load(texts[name])
                got[name] = check_all.answers(lambda: make(module), rows)
        assert all(g == got["letter"] for g in got.values()), title
        print(f"{title}: all four agree on {len(rows):,} rows")
        for name, file in FILES.items():
            lines, edits = count((HERE / file).read_text(), texts[name])
            print(f"  {name:7} {edits:2} edits, {lines:2} lines")
    with tempfile.TemporaryDirectory() as folder:
        for what, pair in (("FINDING", STATE["types"][:2]), ("AWAY", EVENT["types"][:1])):
            said = java.compile_java(change(java.source(), *pair), folder)
            print(f"only the name {what} added: javac reports {said.count('error:')} unfinished switch(es)")

if __name__ == "__main__":
    main()
