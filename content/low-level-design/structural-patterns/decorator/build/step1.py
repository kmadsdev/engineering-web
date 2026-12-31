"""Step 1: a page, and one layer that counts its visits. The page knows nothing about it."""


def page(ticket, path):                  # the thing itself: a ticket and a path in, a page out
    return f"page of {path}"


def count(inner):                        # a layer takes a function and gives back one of the same shape
    def layer(ticket, path):
        layer.visits += 1                # its own work
        return inner(ticket, path)       # the question goes in, the answer comes out
    layer.visits = 0
    return layer


if __name__ == "__main__":
    visit = count(page)
    print(visit("gaspar", "/today"))
    print(visit("gaspar", "/today"))
    print("visits:", visit.visits)
    print("a layer around a layer:", count(visit)("gaspar", "/today"))
