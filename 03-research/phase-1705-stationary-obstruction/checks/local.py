from fractions import Fraction as F
# Gaussian elimination by positive pivots on I + sum of swaps
for n in range(1,7):
    N=2**(n+1)
    H=[[F(int(i==j)) for j in range(N)] for i in range(N)]
    for i in range(N):
        for j in range(1,n+1):
            k=i if (i&1)==((i>>j)&1) else i^1^(1<<j)
            H[i][k]+=1
    for i in range(N):
        t=H[i][i]
        assert t>=0
        if not t:
            assert not any(H[i][i:])
            continue
        for j in range(i+1,N):
            if H[j][i]:
                c=H[j][i]/t
                for k in range(i+1,N):
                    H[j][k]-=c*H[i][k]
print('swap PSD n=1..6')
for i in range(1,201):
    s=F(i,10000)
    x,y=s/2,2*s*(1-s)
    for u in (F(0),F(1,10000),F(1)):
        q=lambda w:F(2,3)-F(1,7)*w+u*w*w
        t=lambda w:(q(w)-q(0))/w
        assert (t(y)-t(x))/(y-x)==u and u*x-t(x)==F(1,7)
print('600 curvature and slope inversions OK')
