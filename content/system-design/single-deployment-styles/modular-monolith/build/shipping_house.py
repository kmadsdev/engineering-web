# Step 5a: the house across the street. The room shop/shipping moves in as it is. Started by step5.py with a folder.
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from shop import open_house, shipping

class Slot(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            note = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            shipping.prepare(db, int(note["order"]), str(note["address"]))
            self.answer(201, {"parcels": shipping.parcels(db)})
        except (KeyError, TypeError, ValueError):
            self.answer(400, {"error": "a note needs an order and an address"})

    def answer(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *any):
        pass

if __name__ == "__main__":
    db = open_house(sys.argv[1], rooms=["shipping"])       # takes only its own wardrobe along
    house = HTTPServer(("127.0.0.1", int(sys.argv[2])), Slot)
    print(house.server_port, flush=True)
    house.serve_forever()
