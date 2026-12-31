"""Step 5: two searches that meet, one from each end."""
from step1 import graph
from step2 import way
from step3 import make_town


def meet(town, start, goal):
    """The shortest way from start to goal, and the calls that it took."""
    if start == goal:
        return [start], 0
    parent = [{start: None}, {goal: None}]                 # one book of names per side
    ring, calls = [[start], [goal]], 0
    while ring[0] and ring[1]:
        size = [sum(len(town[p]) for p in one) for one in ring]
        side = 0 if size[0] <= size[1] else 1              # the cheaper ring goes next, and goes whole
        mine, other, following = parent[side], parent[1 - side], []
        for person in ring[side]:
            for friend in town[person]:
                calls += 1
                if friend in other:                        # the two searches touch
                    left, right = (person, friend) if side == 0 else (friend, person)
                    return way(parent[0], left) + way(parent[1], right)[::-1], calls
                if friend not in mine:
                    mine[friend] = person
                    following.append(friend)
        ring[side] = following
    return None, calls


if __name__ == "__main__":
    print(" -> ".join(meet(graph, "Adebayo", "Jurek")[0]))
    town = make_town(20_000, 16)
    for goal in (7, 77, 777):
        found, calls = meet(town, 0, goal)
        print(f"0 to {goal}: {found}, {calls} calls")
