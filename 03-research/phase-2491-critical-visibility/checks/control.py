from fractions import Fraction as F
from itertools import product
from math import comb
for Q in range(2,12):
    R,k=2*Q-1,2*Q**2
    assert Q*(Q-1)+(Q+1)*Q==k
    assert [(i,j) for i,j in product(range(Q),range(Q+1)) if i*Q==j*(Q-1)]==[(0,0),(Q-1,Q)]
    for i in range(1,9):
        e=F(i,8)
        d=(1+2*(1-e)**(2*Q)+(1-e)**2)/4
        p=e**k/4**R
        q=p*(4*d)**(Q-1)
        c=p/4**R
        assert p==(e**(2*Q)/4)**(Q-1)*(e**2/4)**Q
        assert q==d**(Q-1)*(e**(2*Q)/4)**Q
        assert q>=p>=2*c and comb(R,Q)*(p+q)<=1
assert F(1,2)**8==F(1,256)
print('80 block laws, ten charge relations and half-survival identity passed')
