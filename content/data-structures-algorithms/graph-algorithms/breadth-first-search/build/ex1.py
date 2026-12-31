"""Exercise 1: how many shortest ways lead to each person?"""
from collections import deque
from step1 import graph


def count_ways(graph, start):
    ring, ways, queue = {start: 0}, {start: 1}, deque([start])
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in ring:
                ring[friend] = ring[person] + 1
                ways[friend] = 0
                queue.append(friend)
            if ring[friend] == ring[person] + 1:         # also the second, third ... call counts
                ways[friend] += ways[person]
    return ways


if __name__ == "__main__":
    print(count_ways(graph, "Adebayo"))
