from fractions import Fraction as F
from math import factorial
N=98000
p=F(1,100)
c=1-p
# B = N sum p^k/k
b=N*sum(p**i/i for i in range(1,9))
B=b+N*p**9/(9*c)
def exp_neg(x,n):
    return sum((-x)**i/factorial(i) for i in range(n+1))
def bounds(n):
    return n*(1-exp_neg(b/n,20))**2,n*(1-exp_neg(B/n,21))**2
l,r=bounds(784)
assert l>bounds(783)[1] and l>bounds(785)[1]
assert F('401.12808')<l<r<F('401.12809')
assert 784*(1-exp_neg(B/784,21))<980
assert exp_neg(B/784,21)>F('.25')
assert 3/F('.5')<15 and 76/F('.5')+27/(2*F('.5')**3)<5000
eps=F(1,4)**16+1/sum(F('12.8')**j/factorial(j) for j in range(32))
assert eps<F('.000003')
z=1-c*c+8*eps*c*c
weak=z/(2*N*p*p)
opt=N*p/(2-p)
assert opt/r>F('1.227')
assert weak<F('.001017') and 2*r*weak<F('.82')
assert F('4.26')/F('.99')<F('4.31')
assert (970+p*F('4.31')**3)/F('.99')<982
assert F('4.31')/F('.99')<15 and 982/F('.99')+F('4.31')**3/(2*F('.99')**3)<5000
print('signal factor in (401.12808,401.12809), full supremum',opt)
print('finite assisted risk below 0.001017 and ratio below 0.82')
R=F('.30')
x=4*R**2
den=8*r*(1+x/4+x*x/(10*(1-x)))+24/R**2
assert 4/den>F('.001044') and weak*den/4<F('.975')
print('arbitrary bias signal-only minimax above 0.001044, assisted ratio below 0.975')
