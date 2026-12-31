from fractions import Fraction as Q
def kernel(v):
    return [[x*y for y in v] for x in v]
for a,b in ((Q(1),Q(0)),(Q(3,5),Q(4,5))):
    u,v=[1,a,0],[0,b,1]
    assert all(x*x+y*y==1 for x,y in zip(u,v))
    def rays(f):
        return [kernel([x*y for x,y in zip(mask,f)]) for mask in (u,v)]
    f=[Q(1,3),Q(2,3),Q(2,3)]
    assert sum(x*x for x in f)==1
    assert rays(f)==rays([-x for x in f])
    flip=f[:2]+[-f[2]]
    assert (rays(f)==rays(flip))==(b==0)
    print(a,b,'flip invisible',rays(f)==rays(flip))
