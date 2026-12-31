from math import factorial
# grid y,w from 0 to 5/2, odd truncation index 11
n=256
d=2*n
scale=factorial(24)*d**22
from math import lcm
scale*=lcm(*range(1,25))
def primitive(i):
    return sum((-1)**k*(scale//(factorial(2*k+1)*(2*k+1)*d**(2*k)))*(5*i)**(2*k+1) for k in range(12))
pr={i:primitive(i) for i in range(-n,2*n+1)}
M=10**8
def bound(i):
    # right endpoints in width (distance <=5/d)
    return min((pr[i+j]-pr[i-j])*M//(10*j*scale) for j in range(1,n+1))-((5*M+4*d-1)//(4*d))
b=[bound(i) for i in range(1,n+1)]
assert min(b)>0 and all(x>=y for x,y in zip(b,b[1:]))
tr=sum((M*M+x-1)//x for x in b)
assert tr<2*n*M
print('kernel lower units 1e-8',min(b),'trace upper units 1e-8',(tr+n-1)//n)
