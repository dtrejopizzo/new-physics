from fractions import Fraction as F
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
for t in map(F,['0','1/5','1/3','2/5']):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    A,B=(c,-s,s,c),(c,-s,-s,-c)
    def path(bits):
        u=(1,0,0,1)
        for b in bits:
            u=mul((A,B)[b],u)
        return u
    def visibility(bits):
        return sum(x*y for x,y in zip(path(bits),path([1-b for b in bits])))/2
    v=visibility([0]*4)
    assert v==1-8*s*s*c*c
    assert path([0,0,1,1])==path([1,1,0,0])
    print(s*s,v,visibility([0,0,1,1]))
