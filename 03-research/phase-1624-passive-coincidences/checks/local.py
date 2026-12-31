from fractions import Fraction as F
from itertools import combinations,product
H=((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1))
C=[[0]*4 for _ in range(4)]
axes=((1,0),(0,1),(-1,0),(0,-1))
for f,g0 in combinations(H,2):
    a,b,c,d,e,f0=[F(f[i]*g0[j]-f[j]*g0[i],4) for i,j in combinations(range(4),2)]
    assert a*f0-b*e+c*d==0
    w=a*a+f0*f0+c*c+d*d
    x,y=2*a*f0/w,2*c*d/w
    assert (x*x+y*y)*w==F(1,2)
    print(w,x,y)
    for u,v0 in product(axes,repeat=2):
        s=[x*r for r in u]+[y*r for r in v0]
        for i,j in product(range(4),repeat=2):
            C[i][j]+=w*s[i]*s[j]/64
assert all(C[i][j]==F(3,16)*(i==j) for i,j in product(range(4),repeat=2))
print("central diagonal",C[0][0])
def up(x):
    return -(-x*10**6//1)
n=100000
M=sum((h-h%2)*(h-h%2-2)*(1+(h<n)) for h in range(1,n+1))
m=(3*n*n+1)//4
print("ordered",M)
for l,h in [(105,110),(100,110),(95,110),(75,80),(70,80)]:
    p=F(l,1000)**2
    g=F(h,l)**2
    v=F(64,3)*g/p
    def variance(s):
        return (5*m*g**6*v*s**3+24*n*g**4*v**2*s**2+16*g**2*v**3*s+2*v**4)/M
    best=[]
    print(l,h)
    for k in range(1,51):
        c=F(k,100)
        mid=(1+g**4)/2
        a=1-2*c
        worst=F(0)
        for j in range(1,401):
            lo=F(j-1,200)
            s=F(j,200)
            bias=max(abs(a+c*lo**2/mid-s),abs(a+c*g**4*s**2/mid-lo))
            worst=max(worst,a*a+bias*bias+c*c*variance(s)/mid**2)
        best.append((worst+F(16,10**9),k))
    cost,k=min(best)
    print("box only c/100",k,"risk micro",up(cost))
