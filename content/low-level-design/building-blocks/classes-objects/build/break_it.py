# Break it: three ways around the rule.
import step3, step5

print("1. Past the method")
ben = step3.Account(1002, 3000)
ben._balance -= 5000                   # the underline says "don't", and Python lets you
print("   Ben's balance:", ben.balance)

print("2. The wrong place: eight bytes too far")
step5.new(24, 1001, 10000)
step5.new(48, 1002, 3000)
print("   withdraw(24 + 16, 500):", step5.withdraw(24 + 16, 500))
print("   Ben's number is now", int.from_bytes(step5.memory[48:56], "little"))

print("3. One box for the whole form")
class Card:
    entries = []                       # belongs to the class, not to a card
    def note(self, words):
        self.entries.append(words)
a, b = Card(), Card()
a.note("Ana: -30.00")
print("   Ben's entries:", b.entries)
