# Exercise 1: three candidates. Which one may become the leader? Compare the epoch first, and only then the length.
servers = {"old L, just back": (1, 77), "F1": (2, 61), "F2": (2, 56)}      # name: (epoch of its last line, number of lines)
longest = max(servers, key=lambda s: servers[s][1])
newest = max(servers, key=lambda s: servers[s])                            # Python compares pairs from the left
print("only the length:", longest)
print("epoch, then length:", newest)
assert newest == "F1"
