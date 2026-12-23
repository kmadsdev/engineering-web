# Osei in 15 lines: a pile of sheets, one request, and "no" if no sheet fits
SHEETS = [
    {"Sid": "NursesFetch",  "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch",  "Resource": "morphine"},
    {"Sid": "NursesReturn", "Effect": "Allow", "Principal": "ward-nurse", "Action": "return", "Resource": "morphine"},
]

def decide(request, sheets):
    for sheet in sheets:
        if all(sheet[k] == request[k] for k in ("Principal", "Action", "Resource")):
            return "yes, " + sheet["Sid"]
    return "no, nobody said yes"

if __name__ == "__main__":
    for who, do, what in [("ward-nurse", "fetch", "morphine"), ("ward-nurse", "fetch", "insulin"), ("Ruth", "fetch", "morphine")]:
        print(f"{who:11}{do:7}{what:10}->", decide({"Principal": who, "Action": do, "Resource": what}, SHEETS))
