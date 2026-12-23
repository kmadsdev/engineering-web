# New: the courier. A vendor with two customers borrows a role of ours, without and with a customer number
from step4 import decide, request

VENDOR, SYNC = "777788889999", "111122223333:role/venue-sync"
WITHOUT = [{"Sid": "VendorMaySync", "Effect": "Allow", "Principal": VENDOR + ":*", "Action": "sts:AssumeRole"}]
WITH = [{**WITHOUT[0], "Condition": {"StringLike": {"sts:ExternalId": "marola-7f3c"}}}]
VENDORS_OWN = [{"Sid": "BorrowCustomerRoles", "Effect": "Allow", "Action": "sts:AssumeRole"}]

CUSTOMERS = {"marola": {"number": "marola-7f3c", "role": SYNC},
             "stone":  {"number": "stone-91ab",  "role": SYNC}}         # Mr. Stone typed in Marola's role

def vendor_syncs(customer, trust):                              # the vendor adds the number, not the customer
    c = CUSTOMERS[customer]
    ask = request("sts:AssumeRole", c["role"], VENDOR + ":role/sync", owner="111122223333", sts_ExternalId=c["number"])
    return decide(ask, {"resource": trust, "identity": VENDORS_OWN})

if __name__ == "__main__":
    for name, trust in (("without", WITHOUT), ("with", WITH)):
        for customer in CUSTOMERS:
            print(f"{name:8}number, order of {customer:7}->", vendor_syncs(customer, trust))
