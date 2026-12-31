# Step 5: ask instead of sending again. 17 sits in a queue when the question overtakes it.
# It takes one word, trusting or careful.
import sys
from step3 import NumberedBank

class AskableBank(NumberedBank):
    def ask(self, number):                   # says what is true now, and promises nothing
        return self.book[number][1] if number in self.book else "never seen"

    def cancel(self, number):                # makes the no true for ever, then says it
        self.book.setdefault(number, (None, "refused from now on"))
        return self.ask(number)              # a late debit finds the line, and its amount doesn't fit

def play(way):
    bank = AskableBank()

    def say(ms, words):
        print(f"{ms:>6,} ms  {words:48}balance {bank.balance}")

    say(0, "17 leaves the client and gets stuck in a queue")
    say(1_000, "the limit is over: silence")
    question = bank.ask if way == "trusting" else bank.cancel
    answer = question(17)
    say(1_002, f"{question.__name__}(17): {answer}")
    if answer != "receipt":
        answer = bank.debit(100, 18)
        say(1_014, f"sent anew as 18: {answer}")
    answer = bank.debit(100, 17)
    say(2_000, f"17 leaves the queue: {answer}")
    return bank.balance

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "careful"
    if way not in ("trusting", "careful"):
        sys.exit("say trusting or careful")
    assert play(way) == {"trusting": 300, "careful": 400}[way]
