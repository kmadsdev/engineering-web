# Break it: one word in a "never" decides whether a missing fact is refused or waved through
import copy
from step4 import POLICIES, decide, request

broken = copy.deepcopy(POLICIES)
broken["resource"][1]["Condition"] = {"StringLike": {"aws:SourceVpce": "vpce-9999*"}}      # "never through THAT endpoint"
for name, policies in (("StringNotLike ours", POLICIES), ("StringLike theirs", broken)):
    for path, vpce in (("our endpoint", "vpce-0a17c3"), ("their endpoint", "vpce-9999d1"), ("no endpoint", None)):
        print(f"{name:20}{path:16}->", decide(request(aws_SourceVpce=vpce), policies))
