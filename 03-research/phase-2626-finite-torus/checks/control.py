from math import comb,isqrt,factorial
from fractions import Fraction as F
M=8333
K=405
D=10**100
t=24
def poly(r,amp):
    p=[comb(t,r)]
    for j in range(t):
        b=amp if j<r else -amp
        p=[b*(x+z)+1000*y for x,y,z in zip(p+[0,0],[0]+p+[0],[0,0]+p)]
    return p

def pilot(amp,angles):
    P=[poly(i,amp//2) for i in range(t+1)]
    H=[0]*(K+9)
    loc=0
    for X in P:
        for Y in P:
            A,B=[0]*(4*t+1),[0]*(4*t+1)
            for j,y in enumerate(Y):
                row=(A,B)[(j-t)%2]
                y*=(-1)**(((t-j)%4)//2)
                for i,x in enumerate(X):
                    row[i+j]+=x*y
            a,b=A[2*t+1],-B[2*t+1]
            H[0]+=A[2*t]*D
            if amp==640:angles.append((a,b))
            a,b=angles[loc]
            loc+=1
            if a==b==0:continue
            l=isqrt((a*a+b*b)*D*D)
            u,v=a*D*D//l,b*D*D//l
            c,s=D,0
            for k in range(1,2*t+1):
                c,s=(c*u-s*v)//D,(c*v+s*u)//D
                H[k]+=c*A[2*t+k]-s*B[2*t+k]
    assert H[0]==D*2000**(2*t)
    return [x//2000**(2*t) for x in H]
def moments(amp):
    h=pilot(amp,angles)
    out=[[0]*(K+1) for _ in range(9)]
    for j in range(2*t,K+1):
        if j>2*t:
            # tan(step/2) = 25/(32*(j-19))
            a,b=25,32*(j-19)
            u,v=(b*b-a*a)*D//(b*b+a*a),2*a*b*D//(b*b+a*a)
            c,s=D,0
            nxt=[D]
            for i in range(1,len(h)-1):
                c,s=(c*u-s*v)//D,(c*v+s*u)//D
                nxt.append((2000*c*h[i]+amp*s*(h[i-1]-h[i+1]))//(2000*D))
            h=nxt
        for i in range(9):out[i][j]=h[i]
    return out
def conv(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        if not a:continue
        c=1
        for j,b in enumerate(y):
            z[i+j]+=c*a*b
            c=c*(i+j+1)//(j+1)
    return z
# exp(-i sin(x)/3)
def weight(k):
    return sum(F(comb(n,(n+k)//2)*(-1)**((n+k)//2),6**n*factorial(n)) for n in range(abs(k),8,2))
def node(amp):
    H=moments(amp)
    V=[0]*(3*K+1)
    Z=factorial(7)*6**7
    for k in range(8):
        A=[0]*(K+1)
        for l in ({k,-k}):
            f=weight(l)*Z
            assert f.denominator==1
            A=[a+f.numerator*b for a,b in zip(A,H[abs(1+l)])]
        V=[a+b for a,b in zip(V,conv(A,conv(H[k],H[k])))]
    # p=544/15625
    p=544
    q=15625-3*p
    # Horner for sum binomial(M,j) p^j q^(M-j) V_j
    z=0
    c=comb(M,3*K)
    power=1
    for j in range(3*K,-1,-1):
        z=z*p+c*V[j]*power
        power*=q
        c=c*j//(M-j+1)
    return F(z*q**(M-3*K),15625**M*Z*D**3)
angles=[]
values=[]
for amp in range(640,651,2):
    y=node(amp)
    print('visibility milli',amp,'arm cosine ppb floor',int(y*10**9),flush=True)
    values.append(F(int(y*10**12),10**12))
# degree five interpolation on [0,1]
A=[F(0)]*6
for i,y in enumerate(values):
    poly1=[y]
    for j in range(6):
        if j!=i:poly1=[(5*b-j*a)/(i-j) for a,b in zip(poly1+[0],[0]+poly1)]
    A=[a+b for a,b in zip(A,poly1)]
minimum=min(sum(A[j]*F(comb(i,j),comb(5,j)) for j in range(i+1)) for i in range(6))
# contour error with radius .04 centered at .645
err=F(2704,15625)*8*F(8,7)*F(5,35)**6+(F(1,3**8*factorial(8))+F(1,10**10))*F(5**5*2**5,factorial(5))
C=minimum-err
upper=4*(1-C*C)
lower=F(214843750,8307627187)
print('upper ppb',int(upper*10**9)+1,'lower ppb',int(lower*10**9))
assert 0<C<1 and upper<lower
assert F(1215)*40**2/(2*(1000**2-685**2))<2
assert F(10**7, D)*F(6,5)**357<F(1,10**60)
risk=upper+F(2,M)
print('unit drift upper ppb',int(risk*10**9)+1)
assert risk<lower
