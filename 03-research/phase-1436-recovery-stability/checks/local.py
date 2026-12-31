from fractions import Fraction as F
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def jordan(a,b):
    return tuple((x+y)/2 for x,y in zip(mul(a,b),mul(b,a)))
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def size(a):
    return sum(map(abs,a))
for k in [F(1,4),F(1,8),F(1,16),F(1,32)]:
    z=F(1,2)
    m=((1+z)/2,0,0,(1-z)/2)
    n=(m[0],k/2,k/2,m[3])
    A=(1,k,k,1)
    c=(1-z*z)/(1-z*z-k*k)
    B=(c+(1-c)*z,-c*k,-c*k,c-(1-c)*z)
    assert jordan(A,m)==n and jordan(B,n)==m and mul(A,B)!=mul(B,A)
    def residual(x):
        return sub(x,jordan(B,jordan(A,x)))
    def target(x):
        return sub(x,tuple((x[0]+x[3])*t for t in m))
    basis=[tuple(F(i==j) for i in range(4)) for j in range(4)]
    rows=[list(residual(x)+target(x)) for x in basis]
    rank=0
    for j in range(4):
        i=next((i for i in range(rank,4) if rows[i][j]),None)
        if i is None:continue
        rows[i],rows[rank]=rows[rank],rows[i]
        u=rows[rank]=[x/rows[rank][j] for x in rows[rank]]
        for i in range(4):
            if i!=rank:rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],u)]
        rank+=1
    assert rank==3 and not any(rows[-1])
    K=sum(size(row[4:]) for row in rows)
    X=(F(0),F(1),F(-1),F(0))
    assert residual(X)==tuple((1-c)*x for x in X)
    assert K>=1/(c-1)
    print(k,K,1/(c-1))
