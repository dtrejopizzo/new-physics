from fractions import Fraction as Q
# Binary control, m=4, L=1, T=6. w=1/(16 log 2).
d,m,r=2,4,Q(1,2)
s=1+r
z=Q(3,5)*s
beta=z*s-(1+r*r)
g=beta+(1-r)**2
u=(1-z)*r/g
v=(1-z)*(1-r+(1-r)**2/beta)/g
C0=d/beta+(u+2*v)*(g*d+(1-r)**2)/beta
R=2
N=4*d*d*R*R
B=R*R*N*(1+R*R)**(N-1)
floor=m*(1-r)/2*(v/(2*d*C0*B))**2
assert beta==Q(1,10) and N==64
k=0
assert floor>0
while floor<1:
    k+=1
    floor*=10
print("limiting lower bound between 10^(-%d) and 10^(-%d)"%(k,k-1))
print("u v C0",u,v,C0)
