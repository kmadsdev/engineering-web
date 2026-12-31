# The bytes of an etcd read. RangeRequest: key is field 1, serializable is field 7 (rpc.proto).
# Run: python3 wire.py
def field(number, value):
    """protobuf: number and kind in one byte, then the value. Kind 0 = small number, 2 = bytes."""
    if isinstance(value, bytes):
        return bytes([number << 3 | 2, len(value)]) + value
    return bytes([number << 3 | 0, value])


def grpc(message):
    return b"\0" + len(message).to_bytes(4, "big") + message    # not compressed, length, message


strict = grpc(field(1, b"slope:7"))
relaxed = grpc(field(1, b"slope:7") + field(7, 1))
print("the newest value:  ", strict.hex(" "))
print("any copy will do:  ", relaxed.hex(" "))
print("as text:           ", "".join(chr(b) if 32 <= b < 127 else "." for b in relaxed))
