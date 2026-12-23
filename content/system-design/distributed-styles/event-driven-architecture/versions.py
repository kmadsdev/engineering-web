# Three changes to OrderPlaced, and the receipt program that was written for version 1. Run: python3 versions.py
v1 = {"order": 8412907, "total_cents": 7900, "currency": "EUR"}
changes = {
    "version 1": v1,
    "a field more": {**v1, "gift": True},
    "a field renamed": {"order": 8412907, "amount_cents": 7900, "currency": "EUR"},
    "same field, now without tax": {**v1, "total_cents": 6639},
}

def receipt(data):                         # takes what it needs, ignores what it doesn't know
    return f"{data['total_cents'] / 100:.2f} {data['currency']}"

def strict(data):                          # refuses everything that it doesn't know
    unknown = set(data) - set(v1)
    if unknown:
        raise ValueError(f"unknown: {', '.join(unknown)}")
    return receipt(data)

def attempt(reader, data):
    try:
        return reader(data)
    except (KeyError, ValueError) as error:
        return f"stops, {type(error).__name__}"

assert round(7900 / 1.19) == 6639       # 19 % tax taken out
print(f"{'':<29}{'takes what it needs':<22}refuses unknown fields")
for name, data in changes.items():
    print(f"{name:<29}{attempt(receipt, data):<22}{attempt(strict, data)}")
