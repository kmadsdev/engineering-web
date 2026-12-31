# The answers to the exercises that need a program. Run: python3 answers.py, and then patient or word
import sys

import step3
import step4
import step5

if sys.argv[1:] == ["patient"]:
    class Patient(step3.Nerys):
        def ask(self, m, attempt):
            if attempt > 1:
                return super().ask(m, attempt)
            self.sky.at(self.sky.now + 20, super().ask, m, 1)   # one more note may land first

    step3.Nerys = Patient
    fergus, nerys = step3.race(["NOTE 7"], {"NOTE 1": 30})
    print(len(nerys.notes), "of 20 notes, note 7 landed at", nerys.notes[7], "ms")
elif sys.argv[1:] == ["word"]:
    here, there = ("127.0.0.1", 5000), ("127.0.0.1", 5001)
    question = b"LIST " + step5.word_for(here, 0)               # a word made in second 0
    for second, address in ((0, here), (59, here), (60, here), (0, there)):
        print("second", second, "port", address[1], "->", len(step5.careful(question, address, now=second)), "datagrams")
else:
    landed = {7: 440}
    for buffer in (200, 219, 220):
        print("buffer", buffer, "ms: note 7", "plays" if next(step4.readers(landed, buffer))[2] else "is silent")
