from fractions import Fraction as F
from math import comb,factorial
def moment(s,j):
    return sum(comb(j,k)*F(1,2)**(j-k)*s**k/F(2**k*(k+1)) for k in range(0,j+1,2))
s,t=F(2,5),F(4,5)
assert moment(s,1)==moment(t,1)
a,b=moment(s,2),moment(t,2)
mid=(a+b)/2
gap=F(4,5)*(b-a)/2
n=20000
x=2*n*gap**2/(1+mid**2)
bound=1/sum(x**j/factorial(j) for j in range(81))
print('second moments',a,b,'threshold',mid,'total trials',2*n)
print('classification error upper ppb',-(-bound*10**9//1))
for d in range(1,9):
    # Shifted Legendre perturbation has no moments through d
    k=d+1
    c=[(-1)**(k-i)*comb(k,i)*comb(k+i,i) for i in range(k+1)]
    def integral(j):
        return sum(F(v,i+j+1) for i,v in enumerate(c))
    assert all(integral(j)==0 for j in range(k)) and integral(k)>0
    print('depth',d,'first separating integral',integral(k))
