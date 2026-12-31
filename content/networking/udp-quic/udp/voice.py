# How long should a voice wait for late pieces? Run: python3 voice.py
import math
import random

LOSS, MEAN = 0.001, 10                                      # lost on the way; mean extra delay in ms (exponential), both set
random.seed(43)
late = [random.expovariate(1 / MEAN) if random.random() >= LOSS else math.inf for _ in range(1_000_000)]

if __name__ == "__main__":
    print("buffer  silent, by formula  simulated  one silent piece every")
    for buffer in (0, 20, 40, 60, 80, 100):
        share = LOSS + (1 - LOSS) * math.exp(-buffer / MEAN)
        tried = sum(x > buffer for x in late) / len(late)
        assert abs(share - tried) < 0.002
        print(f"{buffer:3} ms {share:16.2%} {tried:12.2%} {0.02 / share:16.2f} s")
