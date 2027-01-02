from fractions import Fraction as F
from itertools import product
from collections import Counter
for target in ((1,1),(1,-1)):
    for h in product(range(-4,5),repeat=2):
        residues=Counter(((h[0]-target[0])*i+(h[1]-target[1])*j)%8 for i,j in product(range(8),repeat=2))
        assert all(residues[t]-residues[t+4]==64*(h==target and t==0) for t in range(4))
w,e,eps=F(1,6),F(9,10),F(1,2000)
p=w*(1+2*(1-e)**2+3*(1-e)**4)
a=p+w*e**4
b=w*(e**2+e**4)
q=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
r=(1-2*(1-b)**4+(1-2*b)**4)*2*e**2/(1+e**2)**2
v=2*F(39,40)*F(19,20)/(6*p+1)
J=(q*v-4*eps)**2/(q+eps)
upper=F(34026,10**6)
print("Information floor millionths",int(J*10**6))
print("Per shot and clock ratio floors /1000",int(1000*J/upper),int(800*J/upper))
def expneg(x):
    s=t=F(1)
    for i in range(1,81):
        t*=x/i
        s+=t
    return 1/s
fail=0
for prob,vis,x in [(q,v,F(9,100)),(r,F(39,40),F(47,1000))]:
    d=(prob*vis-4*eps)*(x-x**3/6)
    fail+=4*expneg(80000*d*d/(4*(prob+eps)+8*d/3))
print("Failure upper millionths",1+int(fail*10**6))
assert fail<F(1,20)
