# Step 5: a card without any class. Only bytes, places and one function.
import struct
NUMBER, BALANCE, CURRENCY, STATUS, SIZE = 0, 8, 16, 20, 24     # places inside a card
memory = bytearray(3 * SIZE)           # a drawer for three cards, all bytes zero

def new(this, number, balance):        # the constructor. 978 is the euro, 1 means open
    struct.pack_into("<qqiB", memory, this, number, balance, 978, 1)

def withdraw(this, cents):             # the method. "this" says where the card starts
    balance, = struct.unpack_from("<q", memory, this + BALANCE)          # load
    if cents <= 0 or cents > balance:                                    # compare
        return False
    struct.pack_into("<q", memory, this + BALANCE, balance - cents)      # store
    return True

def show(words, this):
    print(f"{words:10}", memory[this:this + SIZE].hex(" ", -8))

if __name__ == "__main__":
    ana, ben = 0 * SIZE, 1 * SIZE      # an object is known by its place
    new(ana, 1001, 10000)
    new(ben, 1002, 3000)
    show("Ana", ana)
    print("withdraw(ana, 3000):", withdraw(ana, 3000))
    show("Ana", ana)
    show("Ben", ben)
    print("withdraw(ben, 5000):", withdraw(ben, 5000))
