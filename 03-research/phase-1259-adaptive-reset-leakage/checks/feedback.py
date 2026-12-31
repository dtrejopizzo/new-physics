from fractions import Fraction as F
from itertools import combinations
from math import comb

def test(W,n,q,J):
    end=q+1+J
    def law(start,ones):
        out={}
        for subset in combinations(range(n),ones):
            r=start
            for i in range(1,n//2+1):
                r+=int(i-1 in subset)
                if i==1: paths={():F(1,comb(n,ones))}
                nxt={}
                for h,p in paths.items():
                    z=r-sum(h)
                    t=F(z,W+1)
                    if sum(h)%2:t=t*t
                    d=out.setdefault((i,h),{})
                    d[r]=d.get(r,0)+p
                    if t:nxt[h+(1,)]=p*t
                    if 1-t:nxt[h+(0,)]=p*(1-t)
                paths=nxt
        return out
    hi,lo=law(q+1,J),law(q,J+1)
    for key in hi.keys() & lo.keys():
        h,l=hi[key],lo[key]
        for i,j in combinations(sorted(h.keys() | l.keys()),2):
            assert l.get(i,0)*h.get(j,0)>=l.get(j,0)*h.get(i,0)
    for i in range(1,n//2+1):
        def mean(a):
            return sum(r*p for (t,_),row in a.items() if t==i for r,p in row.items())
        assert mean(hi)-mean(lo)==F(n-i,n)
    return len(hi.keys() & lo.keys())
count=sum(test(w,n,q,j) for w in range(1,5) for n in range(2,9) for q in range(w) for j in range(n))
print('Ordered common histories',count)
