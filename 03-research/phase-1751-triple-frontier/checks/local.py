from fractions import Fraction as F
from math import comb,isqrt
D=10**12
def root(x):
    y=isqrt(x.numerator*D**2//x.denominator)
    return F(y,D),F(y+1,D)
def show(v):
    return [str((int(a*10**7)-1,int(b*10**7)+1)) for a,b in v]
last=0
for k in range(1,7):
    P,Q,H=([[F(0),F(0)] for _ in range(4)] for _ in range(3))
    def add(A,i,w,x,y):
        A[i][0]+=min(w*x,w*y)
        A[i][1]+=max(w*x,w*y)
    for j in range((k-1)//2+1):
        l=k-2*j
        mult=comb(k,j)-(comb(k,j-1) if j else 0)
        edges=[root(F(i*(l+1-i))) for i in range(1,l+1)]
        L,U=map(sum,zip(*edges))
        a,b=2*L/(l+1),2*U/(l+1)
        B=[[F(0),F(0)] for _ in range(l+1)]
        left,right=F(1),F(1)
        if l==6:
            assert 7*edges[0][1]<L
            L,U=map(sum,zip(*edges[1:-1]))
            a,b=2*L/5,2*U/5
            left,right=2*edges[0][0]/b,2*edges[0][1]/a
            assert 0<left<=right<1
        f=g=F(1)
        for i,(v,w) in enumerate(edges,1):
            if l==6 and i in (1,6):
                r=s=F(i==1)
                low=high=F(24)
            else:
                assert 2*v>=b or l==1
                r,s=f+1-2*w/a,g+1-2*v/b
                if i==l or (l==6 and i==5):r=s=F(0)
                low,high=a*a,b*b
            add(B,i-1,1,low*(1-s),high*(1-r))
            add(B,i,1,low*f,high*g)
            f,g=r,s
        for i in range(l+1):
            for h in range(min(i,l-i)+1):
                for t in range(j+1):
                    w=F(mult*comb(j,t)*(-1)**t*comb(i,h),2**k)
                    v=w*comb(l-i,h)
                    fl,fu=(left,right) if i in (0,l) else (1,1)
                    add(Q,h+t,v,(a*fl)**2,(b*fu)**2)
                    add(H,h+t,v,*B[i])
                    if i<l:
                        r,s=root(F(i+1,l-i))
                        fl,fu=(left,right) if i in (0,l-1) else (1,1)
                        add(P,h+t,w*comb(l-i,h+1),a*r*fl,b*s*fu)
    H[1]=[x-k*k for x in H[1]]
    p,q=P[0]
    assert 2*p/k>last
    last=2*q/k
    if k>=3:assert 3*P[1][0]+5*min(P[2][0],0)>0
    assert sum(max(x[1],0) for x in Q[1:])<p*p
    assert H[1][1]+sum(max(x[1],0) for x in H[2:])<0
    if k==4:cap=last
    print(k,'P',show(P),'Q',show(Q),'constant x1e7',show([(2*k/q,2*k/p)]))
l=F(12,100)
lower=4/(100000*cap*(1+F(22,10)*F(27,100)*l*l)+20/l**2)
upper=2/(16666*p)
print('four lower, six upper in trillionths',int(lower*10**12),int(upper*10**12)+1)
assert lower>F(26072,10**9)>upper
