# Who can read the seat maps? Try every caller through every door that caller can have, instead of one request
from copy import deepcopy
from step4 import POLICIES, decide, request
VENDOR, MINE = "777788889999", {"identity": [{"Sid": "MyOwnSheet", "Effect": "Allow"}]}      # each house says yes to its own
DOORS = {"111122223333:role/checkout": ["vpce-0a17c3", None], "111122223333:role/report": ["vpce-0a17c3", None],
         VENDOR + ":role/sync": ["vpce-5e11d0", None]}          # the vendor has an endpoint of its own
as_is = POLICIES["resource"] + [{"Sid": "VendorReads", "Effect": "Allow", "Principal": VENDOR + ":*",
                                 "Action": "s3:GetObject", "Resource": "seatmaps/*"}]
excepted = deepcopy(as_is)                                      # the never now needs both: a foreign door AND a foreign house
excepted[1]["Condition"]["StringNotLike"]["aws:PrincipalAccount"] = VENDOR
for name, bucket in (("as it stands", as_is), ("vendor excepted", excepted)):
    for who, doors in DOORS.items():
        for door in doors:
            ask = request(who=who, aws_SourceVpce=door, aws_PrincipalAccount=who.split(":")[0])
            answer = decide(ask, {"resource": bucket, **MINE})
            if answer.startswith("yes"): print(f"{name:16}{who} through {door} -> {answer}")
