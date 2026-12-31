from fractions import Fraction as F
from math import factorial
# Conservative sharp-edge constants in inverse-window frequency.
c2=F(256,70)*F(9,4)*6**8
integral=c2/8*(F(1,2*27*9*2*1700**10)-F(1,3*2**300*1500**10))
assert integral>F(1,10**31)
assert 1-F(1000,1500)**2/2>F(1,2)
N=100000
t=F(19,20)
delta=F(1,1250)
x=t*delta/(1-delta)
d=F(999,1000)-t/(1-delta)
b=F(1,64)**8+F(1,2**64)
mu=4*N*x*b/d
def sci(z,upper):
    j=0
    while z<1:
        j+=1
        z*=10
    n=-(-z*1000//1) if upper else z*1000//1
    return f"{n}e-{j+3}"
print("entry lower",sci(integral,False))
for k in range(4):
    r=k+1
    hi=mu**r/factorial(r)
    lo=(x*integral/(1+x*integral))**r/2
    print(k,sci(lo,False),sci(hi,True),sci(64*hi,True))
# Boolean subset inversion of the diagonal Wick convolution.
from itertools import combinations
for n in range(1,7):
    p=range(n)
    a={S:F(1,3+sum(S)+len(S)) for j in range(n+1) for S in combinations(p,j)}
    a[()]=1
    def subs(S):
        return (T for j in range(len(S)+1) for T in combinations(S,j))
    def prod(S,T):
        x=F(1)
        for i in S:
            if i not in T:
                x*=F(1,4+i)
        return x
    m={S:sum(prod(S,T)*a[T] for T in subs(S)) for S in a}
    assert sum((-1)**(n-len(S))*prod(tuple(p),S)*m[S] for S in a)==a[tuple(p)]
print("subset inversion through order six OK")
