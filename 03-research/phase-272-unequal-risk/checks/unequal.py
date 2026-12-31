from fractions import Fraction as F
from math import comb, factorial
beta,C=F('1.16'),F('.94')
# z=t/(1-t), t in [0,1]; check homogeneous polynomial by interpolation differences
def poly(t):
    u=1-t
    D=u*u+t*t/(3*beta**2)
    A=(F('.799')/C)**2*(u+t)**2/4
    B=(F('.732')/C)**2*(u-t)**2/4
    return (D-A)*(D-B)*D-A*B*u*u
def positive(i,n):
    # Recover degree-six Bernstein coefficients from values at j/6.
    M=[]
    for j in range(7):
        t=F(j,6)
        M.append([comb(6,k)*t**k*(1-t)**(6-k) for k in range(7)]+[poly((i+t)/n)])
    for j in range(7):
        M[j]=[v/M[j][j] for v in M[j]]
        for k in range(7):
            if k!=j:M[k]=[a-M[k][j]*b for a,b in zip(M[k],M[j])]
    assert min(row[-1] for row in M)>0
for i in range(32): positive(i,32)
R,m,eps=F('.11'),F('.51'),F('.005')
lower=(1+beta)**2/(100000*m*C*C/2+5*(1+beta**2)/R**2)
# inverse on plane plus projector
c=list(map(F,['.940','.732','.798'])) # opposite i
L=[[((sum(c)-c[i]) if i==j else -c[3-i-j])/3 for j in range(3)] for i in range(3)]
T=sum(L[i][i] for i in range(3))
det=sum(c[i]*c[(i+1)%3] for i in range(3))/3
var=0
for i in range(3):
    col=[(T*(int(i==j)-F(1,3))-L[i][j])/det for j in range(3)]
    p=F(1,3)+F(2,27)*(3*c[i]-sum(c)+4*(eps+R*R))
    var+=F(9,4)*p*sum(x*x for x in col)
tail=1/sum(F(20**k,factorial(k)) for k in range(41))
upper=2*var/25000+(2*R*(eps+R*R/3)/min(c))**2+4*R**2*tail
print('1e-9 rad^2: upper',-(-upper*10**9//1),'lower',lower*10**9//1)
assert upper<lower
