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
    for op in (V,C):
        for i,j in pairs:
            g=dual(op,i,j)
            for k,l in pairs:
                v=dual(V,k,l)
                val=sum(W[x]*t*v.get((x,z),0) for (x,z),t in g.items())/h
                pred=F()
                if op==V:
                    if i//4==j//4:
                        pred=F((i,j)==(k,l),4)+F(i==j and k==l and k//4==i//4,2)
                    elif (i,j)==(k,l):
                        pred=F(71,100)
                elif i//4==j//4 and i//2!=j//2 and (k,l)==(j^1,i^1):
                    pred=(-1)**(i+j)
                assert val==pred,(op.__name__,i,j,k,l,val,pred)
        print(op.__name__,'vs V',len(pairs)**2,'OK')
    t=F(4,5)
    cost=7-t+t*t*F(5,8)
    slack=F(33,25)-2*t+t*t*F(208,400)
    assert slack>0
    cap=1-2/cost
    print('slack',slack,'ceiling',cap,'ratio',cap/F(25,36))
test(2,F(4,5))
