# Step 1: one wire, and everybody hears everything. Run: python3 step1.py
EVERYBODY = "ff:ff:ff:ff:ff:ff"
STATIONS = {"laptop": "00:00:5e:00:53:10", "printer": "00:00:5e:00:53:20", "tablet": "00:00:5e:00:53:30"}

def shout(sender, to, text):
    print(f"{sender} sends to {to}: {text}")
    for name, own in STATIONS.items():
        if name != sender:
            print(f"   {name:8} hears it and", "keeps it" if to in (own, EVERYBODY) else "throws it away")

if __name__ == "__main__":
    shout("laptop", STATIONS["printer"], "print page 1")
    shout("laptop", EVERYBODY, "who has 10.20.0.20?")
