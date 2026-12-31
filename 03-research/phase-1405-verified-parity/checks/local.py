from fractions import Fraction as F
from math import comb
n,m=100000,255
q,J,H,v=F(211,1600),F(32413,181600),F(900,271),F(49,50)
k2=F(34384,51529)
assert F(1,4)<k2<1
def weights(l):
    g=[0]*9
    for j in range(m+1-l):
        g[bin(j^(j+l)).count('1')]+=comb(m-l,j)
    return [F(x,2**(m-l)) for x in g]
w1,w2=weights(1),weights(2)
def evaluate(w,z):
    return sum(t*z**i for i,t in enumerate(w))
err=sum(comb(9,j)*F(1,100)**j*F(99,100)**(9-j) for j in range(5,10))
print('majority error',err)
def ratios(L,b,j,split):
    a=F(1,j)
    z=1-F(b,L)
    u=a*a*b*J
    x=1-a*a*(F(1,3)+b*J+2*H)
    y=1-m*a*a/2
    t=F(1,10*L)
    if split:
        e=b*(t+2*err)
        p=n*(t*t/2+2*t*err+err**2)
        A=(z+z*z)/2-2*e
        D=z-2*e
        s=F(199,200)*(1-e)
    else:
        A,D=evaluate(w1,z),evaluate(w2,z)
        s,p=F(199,200),0
    X=s*J/q*A*A*x*x/(1/(m*v*v*u)+F(m-1,m)*((1-D)/(2*u)+D))
    Y=s*J/q*v*v*y*y/(1+2*k2*H*m*a*a)
    assert min(s*v*A*x*J,s*v*y*J)>F(1,10)
    assert 0<u<F(1,2) and n%b==0 and (1/(a*b))**2+1<4
    loss=p*(1+20*317)
    assert loss<1
    return (1-loss)**2/(1/min(X,Y)+400*n*q*p)
for L in (300000,400000,450000,500000):
    for split in (False,True):
        R,b,j=max((ratios(L,b,j,split),b,j) for b in (1000,1250,2000,2500,4000,5000) for j in range(60,151))
        print(L,'split' if split else 'binary',b,j,R*10**6//1,'fixed',ratios(L,2500,105,split)*10**6//1)
target=ratios(500000,1250,79,False)
lo,hi=400000,500000
while hi-lo>1:
    mid=(lo+hi)//2
    if ratios(mid,1250,82,True)>target:
        hi=mid
    else:
        lo=mid
assert ratios(lo,1250,82,True)<=target<ratios(hi,1250,82,True)
print('fixed designs crossing',lo,hi,'extra time ppm floor',(F(500000,hi)-1)*10**6//1)
