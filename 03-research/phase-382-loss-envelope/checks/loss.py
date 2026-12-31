from fractions import Fraction as F
from math import comb,factorial
def mul(p,q):
    a=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): a[i+j]+=x*y
    return a
e=F('.955')
d=e*(2-e)
q=e*e
A=[(2-e)**2-q,q]
B=[d+q,-q]
U=F('.42046')
p=mul(mul(A,B),[2*U/i for i in range(1,25)])
for poly in [mul([d-q,q],B),mul([0,q],A)]:
    for i,t in enumerate(poly): p[i]-=t
def positive(b,depth):
    if min(b)>0:return 1
    assert depth>0
    left=[b[0]]
    right=[b[-1]]
    while len(b)>1:
        b=[(x+y)/2 for x,y in zip(b,b[1:])]
        left.append(b[0])
        right.append(b[-1])
    return positive(left,depth-1)+positive(right[::-1],depth-1)
m=len(p)-1
leaves=positive([sum(p[i]*comb(j,i)/comb(m,i) for i in range(j+1)) for j in range(m+1)],20)
def cost(x):
    return sum(x**j/j for j in range(1,33))
def top(x):
    return cost(x)+x**33/(33*(1-x))
n=1414
l=F('.501702')
assert n*top(l)<98000*cost(F('.01')) and n*l<980
Q=q*(1-l)
score=n*l/2*((d-Q)/((2-e)**2-Q)+q*l/(d+Q))
eps=F(1,8)**16+1/sum(F('25.6')**j/factorial(j) for j in range(50))
assert eps<F('1e-10')
assert 1-l<F('.71')**2
assert e*(1-F('.71'))/2>F('.13') and e*(1+F('.71'))/2<F('.87')
factor=1+2*eps/F('.13')**2
assert score/factor>414 and U*98000*top(F('.01'))<F('414.14')
assert (score/factor)/(F('401.12809')*e/(2-e))>F('1.129')
print('positive Bernstein pieces',leaves,'full factor between 414 and 414.14')
