# A name that fits in 20 letters and not in 20 bytes. Run: python3 cut.py
def cut(data, limit):
    """The longest beginning of at most `limit` bytes that doesn't split a letter."""
    if len(data) <= limit:
        return data
    end = limit
    while end > 0 and data[end] & 0b11000000 == 0b10000000:      # 10...... is the middle of a letter
        end -= 1
    return data[:end]


if __name__ == "__main__":
    name = "Zo\u00eb Linnea Sandstr\u00f6m"
    data = name.encode()
    print("%s: %d letters, %d bytes" % (name, len(name), len(data)))
    print("cut at 20 bytes: ... %s" % data[:20][-4:].hex(" "))
    try:
        data[:20].decode()
    except UnicodeDecodeError as error:
        print("three systems later:", error)
    print("with cut():      ... %s = %s" % (cut(data, 20)[-4:].hex(" "), cut(data, 20).decode()))
    for text in ("", "Zo\u00eb", "\u00eb" * 20, "\U0001F600" * 7, "a" * 20):
        for limit in range(25):
            part = cut(text.encode(), limit)
            assert len(part) <= limit and text.startswith(part.decode()) and len(part) > min(limit, len(text.encode())) - 4
