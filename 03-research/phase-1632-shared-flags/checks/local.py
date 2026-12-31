from fractions import Fraction as F
from itertools import product
n=25000
def up(x):
    return -(-x*10**9//1)
def down(x):
    return int(x*10**9//1)
for t in (F(11,100),F(9,10),F(95,100),F(98,100)):
    for e1,e2 in product(range(2),repeat=2):
        beta=0
        for a in (0,1):
            p=t*a+(1-t)*e1
            q=t*(1-a)+(1-t)*e2
            beta+=(p*(1-q)+q*(1-p))/2
        assert beta==t+(1-t)**2*(e1!=e2)
    eps=F(2,10**9)

    b=t**8
    print("stream",t,"worst case certified",2*n*eps<=b,"null risk x1e9",down(1920/(n*b)),up(1920/(n*(b-eps))))
    c=(t+(1-t)**2)**8
    h=b*b/c
    # Only use the first 1000 trains to bound the probability of no charge two.
    miss=(1-(1-t)/2)**8000
    diff=(b-h)**2/4
    assert miss<F(1,10**16)
    excess=(n-1)*diff-((b+h)/2)**2-3*n*miss
    print("mixture",t,"cross excess per train x1e9",down(excess))
