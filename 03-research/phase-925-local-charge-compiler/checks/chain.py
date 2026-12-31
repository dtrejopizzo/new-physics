from itertools import product
for x,y in product(range(2),repeat=2):
    assert (-(x^y)+x+y+2*x*y)%4==0
    assert y-(x^y)+x==2*x*y
print('swap phases and Toffoli exponents exact')
for n in range(2,8):
    words=list(product(range(2),repeat=n))
    count=0
    for x in words:
        for y in words:
            if x>=y or sum(x)!=sum(y): continue
            i=[k for k in range(n) if x[k]>y[k]]
            j=[k for k in range(n) if x[k]<y[k]]
            path=[]
            z=list(x)
            for a,b in zip(i,j):
                path.append((tuple(z),a,b))
                z[a],z[b]=z[b],z[a]
            assert tuple(z)==y
            for w in words:
                z=list(w)
                for v,a,b in path+path[-2::-1] if len(path)>1 else path:
                    if z[a]!=z[b] and all(z[k]==v[k] for k in range(n) if k not in (a,b)):
                        z[a],z[b]=z[b],z[a]
                assert tuple(z)==(y if w==x else x if w==y else w)
            count+=1
    print(n,count,'selected transpositions')
