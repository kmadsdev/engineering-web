# Step 1: one call and four worlds. The client sees an answer, or nothing when its second is over.
WORLDS = {"lost": "request lost", "before": "died before the work", "after": "died after the work", "late": "answer too late"}

class Bank:                                  # Mrs. Quist: keeps the balance of account 7
    def __init__(self):
        self.balance = 500

    def debit(self, amount):
        if not 0 < amount <= self.balance:
            return "refused"                 # a clear no: nothing was booked
        self.balance -= amount
        return "receipt"                     # a clear yes

def call(bank, world, *request):             # the way there and back. None means silence
    if world in ("lost", "before"):
        return None                          # nobody did the work
    answer = bank.debit(*request)            # the work is done
    if world in ("after", "late"):
        return None                          # but the client doesn't hear of it in time
    return answer

if __name__ == "__main__":
    print(f"{'world':22}{'the client sees':18}balance")
    for world, name in {"fine": "all is well", **WORLDS}.items():
        bank = Bank()
        print(f"{name:22}{call(bank, world, 100) or 'nothing':18}{bank.balance}")
