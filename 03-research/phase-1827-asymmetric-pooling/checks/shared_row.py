"""Fourfold coincidence and signed hopping by direct Fock annihilation."""
from fractions import Fraction as F
from itertools import product
eta=F(4,5)
def det(word,rows):
    if not rows:
        return 1
    return sum((-1)**j*rows[0].get(v,0)*det(word[:j]+word[j+1:],rows[1:])
               for j,v in enumerate(word))

d={1:1,3:1}
b={5:1}
c={2:1}
r={4:1,6:-1}
words=list(product(range(2),repeat=2))
def amps(s,v):
    return [det([2*i,2*i+1,4+2*j,5+2*j],[s,d,b,v]) for i,j in words]

for s,norm in [({0:1},1),({4:1,6:1},2),({0:1,4:1,6:1},3)]:
    # Integer row s. Last case weights 1/3 and 2/3.
    u,v=amps(s,c),amps(s,r)
    print('squared norm',norm,'c amplitudes',u,'r amplitudes',v)
    assert u==[0,0,int(norm!=1),0]
    assert v==[-int(norm!=2),0,0,0]
    # Normalize the two terms of the shared row separately at equal weight.
pc=F(1,4)*F(1,4)*F(1,2)
pr=F(1,4)*F(1,2)*F(1,2)
assert (pc+pr)/2==F(3,64)
assert pc*pr==F(1,512)
print('balanced fourfold intercept',eta**4*(pc+pr)/2,'slope squared',eta**8*pc*pr)
for k,w,radius in [(4,F(1),F(2,125)),(5,F(97,72),F(7,1000))]:
    target=F(5*k,18)
    e2=12*radius**2
    gap=target-w-e2
    assert gap>0 and gap**2>4*(2-target)*e2
    print('retained',k,'endpoint bound',w,'radius',radius)
success=eta**4*(pc+pr)
contrast2=4*pc*pr/(pc+pr)**2
assert contrast2==F(8,9)
risk=4/(contrast2*50001*success)
assert risk<F(3,1250)
print('success',success,'contrast squared',contrast2,'risk cap',risk)
