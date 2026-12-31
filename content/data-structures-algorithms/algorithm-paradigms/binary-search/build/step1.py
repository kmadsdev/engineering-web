# The smallest thing that works: two fingers and a promise.

def first_yes(lo, hi, yes):
    """The first position with the answer yes. Promise: lo is a no, hi is a yes."""
    while hi - lo > 1:                 # as long as something lies between the fingers
        mid = (lo + hi) // 2
        if yes(mid):
            hi = mid                   # still a yes under the right finger
        else:
            lo = mid                   # still a no under the left finger
    return hi                          # the fingers touch


if __name__ == "__main__":
    def gone(picture):                 # Ludmila's strip: the cake is missing from picture 287 on
        answer = picture >= 287
        print(f"picture {picture:3}  {'gone' if answer else 'there'}")
        return answer

    print("first picture without the cake:", first_yes(0, 480, gone))
