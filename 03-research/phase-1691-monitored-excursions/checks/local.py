from itertools import product,permutations
V=list(product(range(2),repeat=4))
# (memory X,Z,bath X,Z) labels. Signs irrelevant for testing killed vs retained.
def gap(v,high,monitor):
    a,b,c,d=v
    if high:
        c,d=d,c
    w=a,b^c,c,d^a
    return None if monitor and c else w
count=0
for v,perm in product(V,permutations(range(1,4))):
    if v[2]:
        continue
    w=gap(v,1,1)
    if w is None:
        continue
    a,b,c,d=w
    assert c==0
    x,y=divmod(((0,)+perm)[2*a+b],2)
    if d:
        assert gap((x,y,c,d),1,1) is None
    count+=1
assert count==24
print(count,"surviving middle labels and memory permutations checked")
# Relative path overlap for two real rotations. Use unnormalized rotations.
I=(1,0,0,1)
Z=(1,0,0,-1)
R=(1,-1,1,1)
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
for h,k,e,f in product(range(2),repeat=4):
    def path(bit):
        u=I
        for high,error in [(h,e),(k,f)]:
            u=mul(R if high else I,u)
            if error^bit:
                u=mul(Z,u)
        return u
    a,b=path(0),path(1)
    v=mul((a[0],a[2],a[1],a[3]),b)
    assert v[0]==v[3]==(1-k)*2**(h+k) and v[1]==-v[2]
print("16 paired path identities passed")
