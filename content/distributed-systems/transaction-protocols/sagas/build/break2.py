# Break it: the note is written after the call only. The power fails right after the card was charged.
import sys
import step3
import step4

class Saga(step3.Saga):
    def call(self, step, before, action):
        answer = action(f"trip-{self.trip}/{step}")
        self.write(step, answer)            # "before" is never written
        return answer

if __name__ == "__main__":
    if sys.argv[1:] in ([], ["on"]):        # "on": the restart goes on. Otherwise it turns around
        step3.demo(__file__, ["die=4"], [] if sys.argv[1:] else ["back"])
    else:
        step3.main(step4.Company, Saga)
