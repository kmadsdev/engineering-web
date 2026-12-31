# Step 2: silence is taken for a no, so the client sends the debit again.
from step1 import Bank, WORLDS, call

if __name__ == "__main__":
    print(f"{'first try':22}{'second try':12}balance")
    for world, name in WORLDS.items():
        bank = Bank()
        call(bank, world, 100)               # silence
        print(f"{name:22}{call(bank, 'fine', 100):12}{bank.balance}")
