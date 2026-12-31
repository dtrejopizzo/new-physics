"""Exact controls for the three constraint rows and total bare energy.
The sampled pencil coefficients are algebraic test inputs, not optimizers.
"""
from fractions import Fraction as F

def det(x,y,z):
    return sum(x[i]*(y[i-2]*z[i-1]-y[i-1]*z[i-2]) for i in range(3))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

count=0
for n in (1000,10000,100000):
    s=F(1,n)
    for q in (F(1,3),F(3,5)):
        for lam in (F(1,4),F(3,4)):
            for gamma in (F(1,2),F(2)):
                z=[2*s,-s,-q]
                D=[x*x*(F(1,3)+lam**2) for x in z]
                scale=[1/s**3,1/s**3,F(1)]
                rows=[[s*s*x*b for x,b in zip(z,scale)],
                      [b*x**3/(1-lam*x)**2 for x,b in zip(z,scale)],
                      [b*x*x*d for x,b,d in zip(z,scale,D)]]
                rhs=[s*s,F(0),gamma/4]
                columns=list(zip(*rows))
                base=det(*columns)
                assert base>0
                w=[b*det(*(columns[:i]+[rhs]+columns[i+1:]))/base for i,b in enumerate(scale)]
                assert min(w)>0 and dot(w,z)==1
                assert dot(w,[x**3/(1-lam*x)**2 for x in z])==0
                assert 4*dot(w,[x*x*d for x,d in zip(z,D)])==gamma
                c1,c2,c3=[b*abs(x) for x,b in zip(z,w)]
                e1,e2,e3=[1/(2*abs(x)) for x in z]
                b0=c2+c3
                eb=(c2*e2+c3*e3)/b0
                ed=(c3*e2+c2*e3)/b0
                assert c1-b0==1 and c1*e1+b0*eb==sum(w)/2
                assert (c1+b0)*(e1+eb)+ed==sum(w)+e2+e3-e1
                count+=1
print(count,"exact three-row and bare-energy algebra controls passed")
