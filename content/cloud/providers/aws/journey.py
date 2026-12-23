"""The clock of one signed request: launch six machines from an office 10 ms away from the region.
Run: python3 journey.py        The way (10 ms) and the work inside are set values, the sum is computed."""
WAY = 10                                                   # ms, one direction
STEPS = [("laptop", "signs the request with the secret key", 0),
         ("network", "opens the connection, two round trips", 4 * WAY),
         ("network", "the request travels", WAY),
         ("front door", "time stamp, key and seal are checked", 1),
         ("IAM", "may this role launch machines here?", 4),
         ("EC2", "rate, quota and slip number are checked", 5),
         ("EC2", "picks hosts, writes six entries 'pending'", 930),
         ("network", "the answer travels", WAY),
         ("hosts", "machines start, state 'running', the bill starts", 5000)]
def clock():
    t, rows = 0, []
    for who, what, ms in STEPS:
        t += ms
        rows.append((t, who, what))
    return rows
if __name__ == "__main__":
    print("done at      who         what")
    for t, who, what in clock(): print(f"{t:>5} ms    {who:<11} {what}")
    assert clock()[-2][0] == 1000 and clock()[-1][0] == 6000
