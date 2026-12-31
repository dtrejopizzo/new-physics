from collections import defaultdict
# Unnormalized amplitudes, arbitrary finite ladder input matrix units.
for c in [(1,2,1),(1,3,3,1)]:
    P=len(c)
    for j in range(6*P+1):
        for k in range(6*P+1):
            out=defaultdict(int)
            for l in range(-4*P,4*P+1):
                u,v=j-3*P-l,k-3*P-l
                if 0<=u<P and 0<=v<P:
                    out[j-l,k-l]+=c[u]*c[v]
            assert all(3*P<=x<4*P and 3*P<=y<4*P and x-y==j-k for x,y in out)
            assert sum(out.values())==sum(c[x]*c[y] for x in range(P) for y in range(P) if x-y==j-k)
    print(P,(6*P+1)**2,'reset coefficients matched')
