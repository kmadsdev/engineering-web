# Answer 1: how large is the filter, and how often is it wrong in a day?
from step2 import Bloom

f = Bloom(keys=5_000_000, error=0.001)
print(f"{len(f.data) / 1e6:.1f} MB, {f.hashes} hashes")
print(f"{2_000_000 * 0.001:,.0f} useless questions to the database a day, instead of 2,000,000")
