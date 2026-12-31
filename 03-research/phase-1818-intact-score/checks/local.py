from fractions import Fraction as F
from itertools import product
from collections import defaultdict

def test(m,e):
    a=(1<<m)-1
    b=a<<m
    step=2*m
    d=2*step
    r=e/(1-e)
    w={}
    for x in range(1<<step):
        if x&a and x&b:
            continue
        j=bin(x).count('1')
        w[x]=e**j*(1-e)**(m-j)/(2 if j else 1)
    W={x+(y<<step):w[x]*w[y] for x,y in product(w,repeat=2)}
    assert sum(W.values())==1
    def act(x,i,create):
        if bool(x>>i&1)==create:
            return None,0
        return x^(1<<i),(-1)**bin(x% (1<<i)).count('1')
    def C(x,i):
        shift=i//step*step
        if x>>shift & (a|b) not in (a,b):
            return None,0
        y,s=act(x^((a|b)<<shift),i,False)
        return y,-s
    def V(x,i):
        if bin(x>>(i//4*4)&15).count('1')!=1:
            return None,0
        return act(x,i,False)
    def dual(op,i,j):
        out=defaultdict(F)
        for x in W:
            y,s=act(x,j,True)
            if y in W:
                z,t=op(y,i)
                if t: out[x,z]+=s*t*W[y]/W[x]
            y,s=op(x,i)
            if s:
                z,t=act(y,j,True)
                if t: out[x,z]-=s*t
        return out
    pairs=list(product(range(8),repeat=2))
    h=e**2/2
    def D(x,i):
        if bin(x>>(i//4*4)&15).count('1')!=2:
            return None,0
        return act(x,i,False)
    beta=1+r/2-e**2/4
    for op in (V,C,D):
        table={pair:dual(D,*pair) for pair in pairs}
        for i,j in pairs:
            g=dual(op,i,j)
            for k,l in pairs:
                v=table[k,l]
                val=sum(W[x]*t*v.get((x,z),0) for (x,z),t in g.items())/h
                pred=F()
                if op==D:
                    if (i,j)==(k,l):
                        pred=beta if i//4!=j//4 else r if i//2==j//2 else 1
                    if i==j and k==l and i//2==k//2:
                        pred+=1
                elif (i,j)==(l^1,k^1) and k//4==l//4:
                    if op==C and k//2!=l//2: pred=-(-1)**(k+l)
                    if op==V and k//2==l//2: pred=-(-1)**(k+l)
                assert val==pred,(op.__name__,i,j,k,l,val,pred)
        print(e,op.__name__,'vs D',len(pairs)**2,'OK')
    t=2*r/(2*r+3)
    s=1/(2*r+3)
    norm=3+r-2*s-t+t*t*(1+1/r)/2+t*s+s*s*(3+r)
    assert 1-2/norm==1/(2-e)**2
    slack=min(r-1,1+e**2/2)-2*t+t*t*(1/r+F(1,2)-(beta-1)/(2*r))-s*s*(1+r)
    assert 2*(r+1)*(2*r+3)**2*slack==-2*r**3+9*r**2+22*r+16
    print('norm',norm,'slack',slack)
for e in (F(3,4),F(4,5),F(5,6),F(6,7)):
    test(2,e)
