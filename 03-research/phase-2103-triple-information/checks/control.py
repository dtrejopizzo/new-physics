from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return [((a+b)/2,(a-b)/(a+b)) for a,b in tab.values() if a+b]
def info(rows,x=0):
    return sum(q*t*t/(1+t*x) for q,t in rows)
from math import comb
def sqrtbox(q):
    n=isqrt(q.numerator*10**24//q.denominator)
    return n
def rates(e,a,d,N=100000):
    rows=experiment(e,a,d)
    J=info(rows)
    R=F(1,5)
    high=max(info(rows,R),info(rows,-R))
    lo=9/(N*high+42/R**2)
    hi=9/(N*J)
    return J,sqrtbox(lo)//10**6,(sqrtbox(hi)//10**6)+1,1+int(F(sqrtbox(hi)+1,10**6)/(1+F(sqrtbox(F(3,N)),10**12)))
for e in (F(2,5),F(9,10),F(1)):
    for a,d in [(0,1),(0,2),(0,3),(1,3)]:
        J,u,v,h=rates(e,a,d)
        print(e,a,d,int(J*10**9),u,v,h)
    assert experiment(e,0,2)==experiment(e,1,2)
# All eight probabilities are polynomials of degree <=3. Clear the
# denominators with the common product of sixteen central probabilities.
def certificate(ratio):
    vals=[]
    for t in range(1,53):
        e=F(t,1+t)
        x,y=[experiment(e,a,3) for a in (0,1)]
        assert len(x)==len(y)==8
        vals.append((info(y)-ratio*info(x))*prod(q for q,_ in x+y)*(1+t)**51)
    # reconstruct F(t) in ordinary powers by forward differences at 1
    co=[F(0)]*52
    basis=[F(1)]
    for i in range(52):
        for j,b in enumerate(basis):co[j]+=b*vals[0]
        vals=[b-a for a,b in zip(vals,vals[1:])]
        basis=[(a-(i+1)*b)/(i+1) for a,b in zip([0]+basis,basis+[0])]
    return co
def shift(c):
    return [sum(comb(j,i)*c[j] for j in range(i,len(c))) for i in range(len(c))]
def positive(c,depth):
    if min(c)>=0 and c[-1]>0 and any(c):return 1
    if depth==0:raise ValueError("unresolved")
    left=shift(c[::-1])[::-1]
    right=shift(c)
    return positive(left,depth-1)+positive(right,depth-1)
print("lower leaves",positive(certificate(F(1)),12))
print("upper leaves",positive([-x for x in certificate(F(10251,10000))],12))
for t in range(50,80,5):
    e=F(t,100)
    rho=info(experiment(e,1,3))/info(experiment(e,0,3))
    print(e,int(10**6*rho))
