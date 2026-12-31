"""What each layer sees of one visit. A spy between two layers writes down what passes. Run: views.py [stack | ORDER...]"""
import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import LAYERS, ORDER, VISITS, World, play


def watched(order, world, log):
    def spy(inner, name):                      # a layer like the others: same shape, one job
        def layer(ticket, path):
            log.append((world.now, name, "asked for " + path, None))
            start = world.now
            try:
                result = inner(ticket, path)
            except BaseException as error:
                what = "cut off" if type(error).__name__ == "CutOff" else str(error)
                log.append((world.now, name, what, world.now - start))
                raise
            log.append((world.now, name, "the page", world.now - start))
            return result
        return layer
    call = spy(world.server, "server")
    for name in reversed(order):
        call = spy(LAYERS[name](call, world), name)
    return call


def views(order):
    world, log = World(), []
    ticket, path, plan = VISITS[0]
    world.plan = list(plan)
    play(watched(order, world, log), world, ticket, path)
    print("    ms  layer   what happens at its outside")
    for now, name, what, took in log:
        print(f"{now:6}  {name:6}  {what}" + ("" if took is None else f", after {took} ms"))
    print()
    for name in order + ("server",):
        ends = [(what, took) for _, who, what, took in log if who == name and took is not None]
        print(f"{name:6} asked {len(ends)}:", ", ".join(f"{what} {took}" for what, took in ends))


def frames():
    world = World()
    def server(ticket, path):
        for frame in inspect.stack()[:7]:
            code = frame.frame.f_code
            print(f"{os.path.basename(code.co_filename):9} line {frame.lineno:3}  in {code.co_name:7}", frame.code_context[0].strip())
        return "page"
    world.server = server
    call = world.server
    for name in reversed(ORDER):
        call = LAYERS[name](call, world)
    call("gaspar", "/today")


if __name__ == "__main__":
    words = tuple(sys.argv[1:])
    if words == ("stack",):
        frames()
    elif not words or sorted(words) == sorted(LAYERS):
        views(words or ORDER)
    else:
        sys.exit("Say 'stack', or name each layer once: " + " ".join(ORDER))
