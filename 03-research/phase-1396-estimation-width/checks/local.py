from fractions import Fraction as F
from itertools import product
tests=0
for n in range(2,10):
    for q in (F(1,2),F(1,3),F(2,3)):
        for cap in (1,2,3):
            mass=moment=F(0)
            for bits in product((0,1),repeat=n-1):
                p=F(1)
                age=1
                sq=0
                for i,hit in enumerate(bits):
                    width=(age+i)%(cap+1)
                    hazard=q**width
                    p*=hazard if hit else 1-hazard
                    if hit:
                        sq+=age**2
                        age=0
                    age+=1
                mass+=p
                moment+=p*(sq+age**2)
            assert mass==1 and moment<=n*(2/q**cap-1)
            tests+=1
for i in range(101):
    x=F(i,100)
    # exp(x) <= 1/(1-x/2)^2 on this interval
    assert (1-x)<=(1-x/2)**2
print(tests,'adaptive segment laws and 101 multiplier comparisons')
