from fractions import Fraction as F
from math import comb
for f in (-1,2,3,4):
    assert len({j*f%257 for j in range(257)})==257
    assert all(2*k*f%257 for k in range(1,257))
e,w,z,g=F(9,10),F(1,6),F(99,100)**2,F(49,50)
u=1-e
p=w*(1+2*u**2+3*u**4)
a=p+w*e**4
b=w*(e**2+e**4)
S=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
N=(1-2*(1-b)**4+(1-2*b)**4)*2*e**2/(1+e**2)**2
D=2+12*u*u+16*u**4
P=16*w**3*e**8*D*4*w*(1-u*u)
eps=F(1,25000)
m=99328//2
# joint occupancy probabilities ordered 00,01,10,11
for flip in (F(0),F(1,4)):
    weights=[(1-flip)/2,flip/2,flip/2,(1-flip)/2]
    assert sum(weights)==1
    for sign in (-1,1):
        phases=[(a+sign*b)%4 for a in range(2) for b in range(2)]
        real=sum(w*(1,0,-1,0)[k] for k,w in zip(phases,weights))
        imag=sum(w*(0,1,0,-1)[k] for k,w in zip(phases,weights))
        gain=real+imag
        assert (real,imag)==((1-flip,0) if sign==-1 else (0,flip))
        print('flip',flip,'sign',sign,'gain',gain)
        if not gain:continue
        risk=0
        radius={F(1):15,F(3,4):20,F(1,4):62}[gain]
        for q,R,x in [(g*S,g*2*z*F(99,100)*gain/(6*p+1),F(radius,100)),(g*N,g*z,F(8,100))]:
            d=q*R*(F(965,1000)**9*(x-x**3/6)-F(259,1000)**9)-4*eps
            assert d>0
            t=m*d*d/(4*(q+eps)+8*d/3)
            term=total=F(1)
            for j in range(1,81):
                term*=t/j
                total+=term
            risk+=4/total
        print('mean radius x100',radius,'joint ppm upper',-(-risk*10**6//1))
        assert risk<F(1,20)
