from fractions import Fraction as F
from itertools import combinations, product
blocks=[[1,3,6,4],[1,9],[1,3,6,12],[2,18],[1,3,6,20]]
labels=[0,8,8,16,16]
cols=sum(blocks,[])
for row in range(5):
    edges=[i for i,c in enumerate(cols) if c>>row&1]
    print(row,edges)
layers=[[] for _ in range(8)]
for row in range(5):
    edges=[i for i,c in enumerate(cols) if c>>row&1]
    def put(i,start):
        if i==len(edges):return True
        for t in range(8):
            if any(r==row or x==edges[i] for r,x in layers[t]):continue
            layers[t].append((row,edges[i]))
            if put(i+1,0): return True
            layers[t].pop()
        return False
    assert put(0,0)
assert sum(map(len,layers))==26
for i,l in enumerate(layers): print("layer",i+1,l)
count=1
for B,target in zip(blocks,labels):
    for mask in range(1,2**len(B)):
        code=0
        for j,c in enumerate(B):
            if mask>>j&1:code^=c
        if mask==2**len(B)-1: assert code==target
        else: assert code not in labels
        count+=1
print(count,"single-rail strings")
for c1,c2,a in product(range(2),repeat=3):
    n=4+2*c1+2*c2
    if c1!=c2: assert n==6
    else: assert (n+4*a==8)==(c1!=a)
def expneg(x):
    s=t=F(1)
    for j in range(1,81):
        t*=x/j
        s+=t
    return 1/s
eps=F(1,2000)
assert 106*F(4,1000)**2/4<eps
assert 106*F(4,10**6)<eps
fail=0
for q,k,v,x,n in [(F(2975,50000),2500,F(91,100),F(1,10),2),(F(10291,50000),9500,F(39,40),F(45,1000),1)]:
    m=50000*(q-eps)
    b=F(1415,1000)*2*eps/(q-eps)
    gap=v*(x-x**3/6)-b
    assert m>k and gap>0
    fail+=n*(2*expneg((m-k)**2/(2*m))+2*expneg(k*gap*gap/2))
print("Joint failure upper millionths",int(fail*10**6)+1)
assert fail<F(1,20)
