"""Step 2: everybody writes down who told them, and the chain is read backwards."""
import sys
from collections import deque
from step1 import graph


def search(graph, start, goal=None):
    parent = {start: None}               # the mark is now a name: who told me
    queue = deque([start])
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in parent:
                parent[friend] = person
                if friend == goal:       # nobody can reach the goal earlier
                    return parent
                queue.append(friend)
    return parent


def way(parent, goal):
    if goal not in parent:
        return None                      # the news never got there
    chain = []
    while goal is not None:
        chain.append(goal)
        goal = parent[goal]
    return chain[::-1]


if __name__ == "__main__":
    goal = sys.argv[1] if len(sys.argv) > 1 else "Jurek"
    if goal not in graph:
        sys.exit(f"{goal} isn't in this net. Try one of: {', '.join(graph)}")
    found = way(search(graph, "Adebayo", goal), goal)
    print(" -> ".join(found), f"({len(found) - 1} calls)")
