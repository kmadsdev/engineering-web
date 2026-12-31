# Exercise 4: is "at least three of five" better in two buildings or in three? Try all 2^k combinations.
from itertools import product

def stops(zones, node=0.01, zone=0.001):
    """Probability that no majority is left. zones = number of voters in each building."""
    voters = [z for z, count in enumerate(zones) for _ in range(count)]
    total = 0.0
    for z_up in product([True, False], repeat=len(zones)):
        for v_up in product([True, False], repeat=len(voters)):
            alive = sum(up and z_up[z] for up, z in zip(v_up, voters))
            if alive <= len(voters) // 2:
                p = 1.0
                for up in z_up:
                    p *= 1 - zone if up else zone
                for up in v_up:
                    p *= 1 - node if up else node
                total += p
    return total

if __name__ == "__main__":
    for zones in [(3,), (1, 1, 1), (5,), (3, 2), (2, 2, 1), (3, 2, 2), (1, 1, 1, 1, 1)]:
        p = stops(zones)
        print(f"{' + '.join(map(str, zones)):18} stops {p:.2e} of the time = {p * 525_960:5.1f} minutes a year")
