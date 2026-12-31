# Step 5: refuse a request that states its length twice.
# Run: python3 step5.py
from step2 import server
from step3 import by_pieces
from step4 import ANA, SILAS, proxy

def strict(read_body):
    def read(strip, fields):
        if "content-length" in fields and "transfer-encoding" in fields:
            raise ValueError("400 Bad Request: two lengths")
        return read_body(strip, fields)
    return read

if __name__ == "__main__":
    log = []
    send = proxy(server(by_pieces, log), strict(by_pieces))
    twice = SILAS.replace(b"Transfer-Encoding: chunked", b"Content-Length: 5")
    for name, request in (("Silas", SILAS), ("Silas", twice), ("Ana", ANA)):
        try:
            print(name, "gets", send(request))
        except ValueError as error:
            print(name, "gets", error)
    print("the server read:", [first for first, fields, body in log])
