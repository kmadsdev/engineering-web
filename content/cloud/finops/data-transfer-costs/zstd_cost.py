# Compression against transfer. Run: python3 zstd_cost.py (needs Python 3.14). Data is generated, seed 20.
import random,time,zlib,compression.zstd as z
random.seed(20)
R=["seatmap","search","cart","checkout","pay","user"];Z=["use1-az1","use1-az2","use1-az4"]
def line(i):
    r=random.choice(R)
    return ('{"ts":"2026-12-22T09:%02d:%02d.%03dZ","level":"%s","service":"%s","zone":"%s","trace":"%032x","user":%d,"path":"/v2/%s/%d","status":%d,"ms":%.1f,"bytes":%d}\n'%(i//60000%60,i//1000%60,i%1000,random.choices(["info","warn","error"],[96,3,1])[0],r,random.choice(Z),random.getrandbits(128),random.randrange(5_000_000),r,random.randrange(40000),random.choices([200,304,404,500],[90,6,3,1])[0],random.lognormvariate(3,.8),random.randrange(200,60000)))
d="".join(line(i) for i in range(200_000)).encode(); B=1<<20
ch=[d[i:i+B] for i in range(0,len(d),B)]
print(f"{len(d)/1e6:.1f} MB of log lines in {len(ch)} blocks of 1 MiB, one thread, zstd {z.zstd_version}")
def run(f):
    b=9e9
    for _ in range(2):
        t=time.process_time();o=[f(c) for c in ch];b=min(b,time.process_time()-t)
    return b,o
D=lambda b:len(d)/1e6/b
print("codec     ratio  comp MB/s  decomp MB/s")
rows=[("none",1,0)]
def show(n,c,u):
    b,o=run(c); t=9e9
    for _ in range(2):
        s=time.process_time();[u(x) for x in o];t=min(t,time.process_time()-s)
    rows.append((n,len(d)/sum(map(len,o)),1000/D(b)))
    print(f"{n:<8}{len(d)/sum(map(len,o)):7.3f}{D(b):11.1f}{D(t):13.1f}",flush=True)
show("gzip 6",lambda c:zlib.compress(c,6),zlib.decompress)
for l in (-5,1,3,6,9,12,15,19): show(f"zstd {l}",lambda c:z.compress(c,level=l),z.decompress)
CORE=0.048/3600  # $ per vCPU second
print("\ntotal cents per GB of raw logs: CPU + transfer, a vCPU as fast as this core / half as fast")
print("codec    "+"".join(f"   ${p}/GB     " for p in (.02,.05,.135)))
for n,r,s in rows:
    print(f"{n:<9}"+"".join(f"{100*(s*CORE+p/r):6.3f}/{100*(2*s*CORE+p/r):6.3f}   " for p in (.02,.05,.135)))
