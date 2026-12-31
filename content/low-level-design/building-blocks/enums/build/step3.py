# Step 3: a reader that says "I don't know this one", and keeps the number.
from step2 import Status

def read(number):
    try:
        return Status(number), number
    except ValueError:
        return None, number                     # no name, but the number isn't lost

def halle(number):
    status, number = read(number)
    if status is Status.PAID:
        return "HAND OUT the board"
    if status is None:
        return f"ASK the office (status {number}, please update)"
    return "wait" if status is Status.CREATED else "keep the board"

if __name__ == "__main__":
    for payment, number in {7001: 6, 7002: 2, 7003: 4}.items():
        print(payment, halle(number))
