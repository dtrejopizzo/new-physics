from fractions import Fraction as Q
from itertools import product
count=0
for n in range(3,11):
    signs=list(product((-1,1),repeat=n))
    def f(s):
        return 2+s[0]+s[0]*s[1]
    for start in range(n):
        coef=[(j+1 if j>=start else 0) for j in range(n)]
        norm=sum(x*x for x in coef)
        z=[sum(a*b for a,b in zip(s,coef))**2 for s in signs]
        assert sum(z)==len(z)*norm
        assert sum(t*t for t in z)<=3*len(z)*norm**2
        if start>=2:
            assert sum(f(s)*t for s,t in zip(signs,z))==2*len(z)*norm
        count+=1
for n in range(1,101):
    weights=[Q(1,5*2**j) for j in range(1,n+1)]
    tail=Q(1,5*2**n)
    assert Q(3,5)+2*(sum(weights)+tail)==1
    mean=Q(3,10)+tail
    for j,w in enumerate(weights,1):
        b=Q(1,j+2)
        mean+=w*b+w*(1-b)
    assert mean==Q(1,2)<Q(3,5)
print(count,'sign tests; 100 paired truncations with exact tail; atom excess',Q(3,5)-mean)
