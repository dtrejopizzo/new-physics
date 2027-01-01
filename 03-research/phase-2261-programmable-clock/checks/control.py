from fractions import Fraction as F
from math import comb
def rank(a):
    for i in range(len(a)):
        j=next(j for j in range(i,len(a)) if a[j][i])
        a[j],a[i]=a[i],a[j]
        for j in range(i+1,len(a)):
            b=a[j][i]/a[i][i]
            a[j]=[x-b*y for x,y in zip(a[j],a[i])]
for m in range(1,9):
    r=m+1
    rank([[F((i+1)**(j+1)-i**(j+1),j+1) for j in range(r)] for i in range(r)])
    # G is the derivative of v^(m+3)(1-v)^(m+3)
    g=[(m+2+i,(-1)**i*comb(m+3,i)*(m+3+i)) for i in range(m+4)]
    assert sum(F(c,p+1) for p,c in g)==0
    for j in range(m+2):
        assert sum(c*comb(p,j) for p,c in g)==0
    for extra in range(3):
        a=F(1,2*m+3+extra)
        assert (2*m+1+extra)*a-1==-2*a
    print(m,*[str(F(2,2*m+3+i)) for i in range(3)])
print('mass matrices nonsingular, boundary jets and zero integral verified')
