# Answers to the exercises. Run: python3 answers.py 1   (or 2, 3, 4)
import sys

def one():                                 # an account with 3 million followers at Praça
    for title, load in (("average", 10e6 * 200 / 86_400), ("peak", 10e6 * 200 / 86_400 * 2.94)):
        print(f"{title}: {3e6 / (100_000 - load):.0f} s until the last follower has the post")

def two():                                 # decide per pair: a robot posts 144 times a day, a reader looks 0 to 20 times
    pairs = [(author_posts, looks) for author_posts in (0.2, 2, 144) for looks in (0.1, 1, 10, 20)]
    push, pull, best = sum(p for p, _ in pairs), sum(r for _, r in pairs), sum(min(pair) for pair in pairs)
    print(f"always copy {push:.1f}, always look {pull:.1f}, the rarer one per pair {best:.1f}")
    print("pairs that should be pulled:", [pair for pair in pairs if pair[0] > pair[1]])

def three():                               # a group in which each member writes 20 messages a day
    for members in (50, 500, 5_000):
        print(f"{members:5,} members: {members * 20:7,} messages, {members * 20 * (members - 1):11,} copies a day")

def four():                                # as in break.py, but the app remembers how many arrivals it has seen
    import step2
    from step2 import ANA, LUA, RUI, box, queue, tick
    step2.post(LUA, 1); step2.post(ANA, 2); step2.post(LUA, 3)
    queue.remove((RUI, 3)); queue.appendleft((RUI, 3))
    seen = 0
    for now in range(1, 451):
        tick()
        if now in (40, 240, 440):
            new = box[RUI][seen:]; seen = len(box[RUI])                       # the box is in the order of arrival
            print(f"tick {now:3}: arrived since the last look: {sorted(new, reverse=True)}")

[one, two, three, four][int(sys.argv[1]) - 1]()
