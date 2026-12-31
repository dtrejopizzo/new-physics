from fractions import Fraction as Q
from itertools import product
count = 0
for a,b,h,k in product(range(5),range(5),range(-4,5),range(-4,5)):
    if a+b==0: continue
    x=Q(a*b*(h+k),a*a+b*b)
    assert (b*x-a*h)**2+(a*x-b*k)**2==Q((a*a*h-b*b*k)**2,a*a+b*b)
    count+=1
for h,x in product(range(-4,5),range(-12,13)):
    assert (max(-4,min(x,4))-h)**2 <= (x-h)**2
# Bell basis on two spins. H_X has one-site flips of weights 1/2,1/4
# with factors 2 and 1/2 for p=1/5. Pure A gives squared row
# norm minus the squared real diagonal. The diagonal vanishes here.
for sign in (-1,1):
    row=[0,Q(1,8)+sign,Q(1,4)+sign*Q(1,2),0]
    assert sum(x*x for x in row)/2==Q(85,128)+sign*Q(1,4)
g=Q(419,517)
assert 2*(1+g)/12<Q(1,3) and Q(9,4)<4 and 2*14**2==392
print(count,'least squares tests, 225 clipping tests, two Bell rows and constants passed')
