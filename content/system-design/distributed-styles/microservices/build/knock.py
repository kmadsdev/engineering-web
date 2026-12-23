# Knock at one stand by hand. Run: python3 knock.py
import atexit, http.client, json, subprocess, sys, tempfile

with tempfile.TemporaryDirectory() as folder:
    stand = subprocess.Popen([sys.executable, "service.py", "stock", folder], stdout=subprocess.PIPE, text=True)
    atexit.register(stand.kill)                            # if this program falls over, the stand closes too
    port = int(stand.stdout.readline())                    # the first line that the stand prints is its door number
    for number in ("1", "1", "2"):                         # slip 1 comes twice
        line = http.client.HTTPConnection("127.0.0.1", port)
        line.request("POST", "/reserve", json.dumps({"item": "kettle", "quantity": 6}), {"Idempotency-Key": number})
        answer = line.getresponse()
        print("slip", number, "->", answer.status, answer.read().decode()); line.close()
    stand.kill(); stand.wait(); stand.stdout.close()
