from fractions import Fraction as Q

def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
                 for i in range(2) for j in range(2))

def sym(a,b):
    return tuple((x+y)*Q(1,2) for x,y in zip(mul(a,b),mul(b,a)))

def dist(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))*Q(1,2)

Z=(1,0,0,-1)
count=0
for n in range(-10,11):
    t=Q(n,100)
    x=2*t/(1+t*t)
    y=(1-t*t)/(1+t*t)
    A=(x,y,y,-x)
    I=(1,0,0,1)
    target=(x,0,0,x)
    assert abs(x)<=Q(1,4) and mul(A,A)==I and sym(Z,A)==target
    for i in range(-4,5):
        for j in range(-4,5):
            B=tuple(Q(i,4)*v for v in Z)
            C=(0,Q(j,4),Q(j,4),0)
            assert dist(sym(B,C),target)<=2*(dist(Z,B)+dist(A,C))
            count+=1
print(count,"rational product bounds passed")
for m in range(2,8):
    k=2**(m//2)
    for r in range(1,m*(m-1)//2+1):
        for d in range(k,4*k+1):
            slots=37*(d//k)
            K=1
            while (K+1)**r<=slots:
                K+=1
            assert K**r*k<=37*d and 37*d<=(2*K)**r*2*k
print("grid capacity checks passed")
