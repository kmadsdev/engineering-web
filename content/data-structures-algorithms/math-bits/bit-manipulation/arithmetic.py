# Every computed number of Bit Manipulation. Run with Python 3.10 or later: python3 arithmetic.py
import math, datetime
b = lambda x, w=8: format(x & (2**w - 1), f'0{w}b')
print('== 180 by hand, 8 bits')
x = 180
for n, v in [('x', x), ('x - 1', x-1), ('x & (x - 1)', x & (x-1)), ('~x', ~x), ('-x', -x), ('x & -x', x & -x), ('x ^ (x - 1)', x ^ (x-1)), ('x | (x - 1)', x | (x-1))]:
    print(f'{n:12s} {b(v)} {v & 255:4d}')
t = x
while t: print('  one at', (t & -t).bit_length() - 1, 'rest', b(t & (t-1))); t &= t-1
print('== 16 people')
A, B, C = 0x5BF6, 0x26BD, 0x0208
for n, v in [('active', A), ('brazil', B), ('paused', C), ('A & B', A & B), ('~C', ~C & 0xffff), ('A & B & ~C', A & B & ~C & 0xffff)]:
    print(f'{n:12s} {b(v,16)} {v:#06x} ones {bin(v).count("1")}  members {[i for i in range(16) if v >> i & 1]}')
print('== popcount by adder tree, 180')
v = 180; s1 = (v & 0x55) + (v >> 1 & 0x55); s2 = (s1 & 0x33) + (s1 >> 2 & 0x33); s3 = (s2 & 15) + (s2 >> 4)
print(b(v), b(s1), b(s2), s3)
print('== REF-M: 1 GB (10^9 B), 3.7 GHz, one core reads 37 GB/s')
f, bw, GB = 3.7e9, 37e9, 1e9
print(f'memory {bw/f:.1f} B/cycle = {bw/f/8:.2f} words/cycle, {GB/bw*1e3:.1f} ms')
for n, w in [('1 popcnt per cycle', 8), ('2 per cycle (popcnt + add on 4 ALUs)', 16), ('4 per cycle (register only)', 32), ('vpopcntq zmm, 1 per cycle', 64)]:
    print(f'{n:40s} {w:3d} B/cycle {w*f/1e9:6.1f} GB/s {GB/(w*f)*1e3:6.2f} ms')
print('memory feeds', f'{bw/f/64*100:.1f} % of what vpopcntq zmm could count; cores of 37 GB/s that fill 307.2 GB/s: {307.2/37:.1f}')
print('== filter, 1e9 rows, 125 MB each')
N = 125e6
for n, k in [('step by step: 2N+N+N(rfo), 2N+N, N', 8), ('blocks in L2: 3N', 3)]: print(f'{n:40s} {k*N/1e6:6.0f} MB {k*N/bw*1e3:5.1f} ms')
print('block 32 KiB x 4 =', 4*32, 'KiB of L2;', N/32768, 'blocks')
print('== rank: 64 bits per 2048'); print(64/2048*100, '%', N/32/1e6, 'MB for 1e9 bits; blocks of 512 bits:', 1e9/512)
print('== roaring')
print('containers', math.ceil(1e9/65536), ' limit', 8192/2, ' runs', (8192-2)//4)
for n, p in [('active 40 %', .4), ('brazil 5 %', .05), ('paused 0.1 %', .001)]:
    c = 65536*p; s = min(2*c, 8192); print(f'{n:14s} {c:8.1f} per container, {s:7.1f} B, total {s*1e9/65536/1e6:6.1f} MB, bits per value {s*8/c:.1f}')
print('== intersect 10 with 4,000')
m, M = 10, 4000
print('merge', m+M, ' binary', m*math.ceil(math.log2(M)), ' gallop about', round(m*2*math.log2(M/m)))
print('== date 2026-12-22 in year<<9 | month<<5 | day')
d = 2026 << 9 | 12 << 5 | 22; print(d, hex(d), b(d, 32), d >> 9, d >> 5 & 15, d & 31, (2026 << 9 | 12 << 5 | 23) > d)
z = 0x3FB999999999999A; print('0.1:', z >> 63, hex(z >> 52 & 0x7ff), z >> 52 & 0x7ff, hex(z & 2**52-1))
print('== snowflake')
ms = int(datetime.datetime(2026, 12, 22, 12, tzinfo=datetime.timezone.utc).timestamp()*1000); ep = 1288834974657
i = (ms-ep) << 22 | 37 << 12 | 5
print('ms', ms, 'since epoch', ms-ep, 'id', i, 'bits', i.bit_length(), 'double', int(float(i)), 'diff', int(float(i))-i, 'spacing', int(math.ulp(float(i))))
print('decode', (i >> 22)+ep, i >> 12 & 1023, i & 4095, ' decoded after rounding', (int(float(i)) >> 22)+ep, int(float(i)) >> 12 & 1023, int(float(i)) & 4095)
print('41 bits:', 2**41/1000/86400/365.25, 'years, ends', datetime.datetime.fromtimestamp((ep+2**41)/1000, datetime.timezone.utc))
print('2^53 reached after', 2**53/2**22/86400e3, 'days', datetime.datetime.fromtimestamp((ep+2**31)/1000, datetime.timezone.utc), ' ids per second', 4096*1000*1024)
print('== byte C3 as signed char', 0xC3-256, 'index', hex((0xC3-256) & 2**64-1))
print('== list against bitmap, 1e9 members, MB')
for n in (10**6, 31_250_000, 5 * 10**7, 4 * 10**8): print(f'{n:11,} members: list {4*n/1e6:7.1f}  bitmap 125.0')
assert 4 * 31_250_000 == 10**9 / 8
print('== one block of 65,536: list, bitmap, runs of strewn members')
for n in (66, 1000, 3277, 4096, 4097, 10000): print(f'{n:6,} members: {2*n:6,} 8,192 {2 + 4*n*(65536-n+1)/65536:9,.0f}')
print('== two cores: 180 | 64, 180 | 8, both', 180 | 64, 180 | 8, 180 | 64 | 8)
