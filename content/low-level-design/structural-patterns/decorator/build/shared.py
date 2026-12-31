"""Break it: the cache outside the login check, a larger key, and a check outside that only says yes or no."""
from step3 import FAMILIES, LAYERS, ORDER, VISITS, Refused, run

SWAPPED = ("count", "cache", "login", "retry", "limit")


def cache_by_ticket(inner, world):
    kept = {}

    def layer(ticket, path):
        if (ticket, path) not in kept:
            kept[ticket, path] = inner(ticket, path)
        return kept[ticket, path]
    return layer


def login_yes_or_no(inner, world):
    def layer(ticket, path):
        world.asked += 1
        world.wait(20)
        if ticket not in FAMILIES:
            raise Refused("please log in")
        return inner(ticket, path)       # good ticket, but the path stays "/today"
    return layer


def whose(inner, world):                 # here the server looks up the child itself, by the ticket
    return lambda ticket, path: inner(ticket, FAMILIES[ticket] + path)


def show(title, order, layers, visits):
    print(title)
    rows, _ = run(order, layers, visits)
    for ticket, path, result, ms, asked, calls in rows:
        print(f"  {ticket:6} {path:7} {ms:5} ms  login {asked}  {result}")


if __name__ == "__main__":
    today = VISITS[1:4]
    show("cache outside the login check, key: path", SWAPPED, LAYERS, today)
    show("the same order, key: ticket and path", SWAPPED, dict(LAYERS, cache=cache_by_ticket), today)
    show("the check outside, but it leaves the path alone", ORDER + ("whose",),
         dict(LAYERS, login=login_yes_or_no, whose=whose), today)
