# A whole group stands still for some days. What does it never see, and what does it read twice? Run: python3 overtaken.py
RATE = 1e9 / 64                                           # clicks a day in one partition
BOOKMARK = 7                                              # days until the bookmark of an empty group is deleted, Kafka's default

def back(days, kept, policy):                             # days down, days that are kept: days never seen, days read twice
    if days < min(kept, BOOKMARK):
        return 0, 0                                       # the bookmark is there, and points into the log
    if policy == "none":
        return None                                       # an error, and nothing is read
    if policy == "latest":
        return days, 0                                    # on to the end of the log
    return max(0, days - kept), max(0, kept - days)       # back to the oldest click

if __name__ == "__main__":
    print("kept  down  policy     never seen          read twice")
    for kept, days in ((7, 3), (7, 8), (30, 8)):
        for policy in ("earliest", "latest", "none"):
            result = back(days, kept, policy)
            cells = "stops with an error" if result is None else "%2d days = %3.0f M    %2d days = %3.0f M" % (
                result[0], result[0] * RATE / 1e6, result[1], result[1] * RATE / 1e6)
            print("%4d  %4d  %-9s  %s" % (kept, days, policy, cells))
    assert back(8, 7, "earliest") == (1, 0) and back(8, 7, "latest") == (8, 0) and back(8, 30, "earliest") == (0, 22)
