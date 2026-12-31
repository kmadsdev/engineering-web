# Step 4: a plan for one site: 12 subnets, the largest first, each on a border of its own size.
# Run: python3 step4.py 10.20.0.0/20 with     (with = four subnets exist already)
#      python3 step4.py 10.20.64.0/20         python3 step4.py forty
import sys
from step1 import prefix, text
from step2 import last, show, size
from step3 import pieces

HOSTS = [900, 450, 230, 200, 120, 120, 60, 40, 40, 40, 40, 40]
EXIST = {"10.20.0.0/24": 200, "10.20.6.128/26": 40, "10.20.6.192/26": 40, "10.20.7.192/26": 40}


def length_for(hosts):
    """Room for the hosts, the router, the network and the broadcast address."""
    return next(k for k in range(30, -1, -1) if size(k) >= hosts + 3)


def plan(block, needs, taken=()):
    """[(net, hosts)] in the order of the addresses. taken stays where it is."""
    done = [(prefix(p), h) for p, h in dict(taken).items()]
    for hosts in sorted(needs, reverse=True):
        length = length_for(hosts)
        for base in range(block[0], last(block) + 1, size(length)):      # only borders of its own size
            end = base + size(length) - 1
            if end <= last(block) and all(end < n[0] or base > last(n) for n, _ in done):
                done.append(((base, length), hosts))
                break
        else:
            raise ValueError(f"no room for {hosts} hosts in {show(block)}")
    return sorted(done)


def forty(block=prefix("10.20.4.0/22"), step=40):
    """What if every hotel gets exactly 40?"""
    total = 0
    for i in range(size(block[1]) // step):
        first = block[0] + i * step
        nets = pieces(first, first + step - 1)
        total += len(nets)
        if i in (0, 1, 17):
            print(f"chairs {i * step:3} to {i * step + step - 1}:", ", ".join(map(show, nets)))
    print(f"{size(block[1]) // step} pieces of {step} need {total} prefixes, {size(block[1]) // 64} pieces of 64 need {size(block[1]) // 64}")


if __name__ == "__main__":
    if sys.argv[1:] == ["forty"]:
        sys.exit(forty())
    if len(sys.argv) < 2:
        sys.exit("give me a block, such as 10.20.64.0/20")
    block, taken = prefix(sys.argv[1]), EXIST if "with" in sys.argv else {}
    needs = list(HOSTS)
    for hosts in taken.values():
        needs.remove(hosts)
    try:
        rows = plan(block, needs, taken)
    except ValueError as problem:
        sys.exit(print(problem))
    for net, hosts in rows:
        print(f"{show(net):16} to {text(last(net)):12} {hosts:4} hosts in {size(net[1]):5}", "exists" if show(net) in taken else "")
    used = sum(size(net[1]) for net, _ in rows)
    print(f"used {used:,} of {size(block[1]):,} addresses = {used / size(block[1]):.0%}")
