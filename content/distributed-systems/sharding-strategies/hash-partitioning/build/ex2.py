# Exercise 2: with how many nodes can 480, 512 and 16,384 pieces be shared so that all have the same?
for pieces in 480, 512, 16384:
    fits = [n for n in range(1, 101) if pieces % n == 0]
    uneven = lambda n: -(-pieces // n) / (pieces / n) - 1          # fullest node above the average
    worst = max(range(1, 101), key=uneven)
    print(f"{pieces:6} pieces: even with {len(fits)} of the numbers 1 to 100: {fits}")
    print(f"{'':6} 48 nodes: fullest {uneven(48):.1%} above average. Worst up to 100 nodes: {worst} with {uneven(worst):.1%}")
