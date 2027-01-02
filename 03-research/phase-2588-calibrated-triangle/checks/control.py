from fractions import Fraction as Q
for z in (1,1j,1+1j):
    axes=(1,-1j)
    assert sum(2*(z*x*y.conjugate()).real*x.conjugate()*y for x in axes for y in axes)/4==z
for T in range(2,101):
    assert max(i*(T-i) for i in range(1,T))==T//2*(T-T//2)
n=m=8333
N=Q(n*m,n+m)
w=Q(2,5)
b=Q(4,5)**2*Q(3,4)
h=b/2
j=w*w*(1-w)*b*b/2+w**3*b*b/(2+b)
f=w*w*(1-w)*h*h/2+w**3*h*h*(2-h)/(4*(1-h*h))
assert 0<f<j<=w*w*b*b/2
assert n*(1-Q(n,n+m))**2+m*Q(n,n+m)**2==N
print('incident',6*(n+m),'effective',N,'F coefficient',N*f,'J coefficient',N*j)
