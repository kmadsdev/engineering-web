# Exercise 1: the owner was away for two weeks, and the oldest lines are gone. Where does her program go on?
class Gone(Exception):
    pass

def start(bookmark, oldest, end, policy):          # the first line this reader gets, and how many it never sees
    if oldest <= bookmark <= end:
        return bookmark, 0
    if policy == "none":
        raise Gone("line %d is gone, the book has %d to %d" % (bookmark, oldest, end - 1))
    new = {"earliest": oldest, "latest": end}[policy]
    return new, max(0, new - bookmark)

if __name__ == "__main__":
    for bookmark in (900, 815):
        for policy in ("earliest", "latest", "none"):
            try:
                print("bookmark %d, %-8s: goes on at %d, never sees %d lines" % ((bookmark, policy) + start(bookmark, 852, 932, policy)))
            except Gone as error:
                print("bookmark %d, %-8s: stops, %s" % (bookmark, policy, error))
    assert start(815, 852, 932, "earliest") == (852, 37) and start(815, 852, 932, "latest") == (932, 117)
