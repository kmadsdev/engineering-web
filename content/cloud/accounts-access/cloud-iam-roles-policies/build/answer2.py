# A "never" that skips requests without the fact: both conditions must hold
import copy
from step4 import POLICIES, decide, request
mine = copy.deepcopy(POLICIES)
mine["resource"][1]["Condition"]["Null"] = {"aws:SourceVpce": "false"}                     # the fact must be there
for path, vpce in (("our endpoint", "vpce-0a17c3"), ("their endpoint", "vpce-9999d1"), ("no endpoint", None)):
    print(f"{path:16}->", decide(request(aws_SourceVpce=vpce), mine))
