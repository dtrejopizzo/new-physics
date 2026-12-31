from fractions import Fraction as F

def column(v):
    a,b,c,d=v
    return [50,a*a-b*b,2*a*b,c*c-d*d,2*c*d,a*c+b*d,a*d-b*c,a*a+b*b-c*c-d*d]

def solve(V):
    n=len(V)
    A=[[F(column(v)[i]) for v in V]+[F(50 if i==0 else 0)] for i in range(n)]
    det=1
    for i in range(n):
        k=next(k for k in range(i,n) if A[k][i])
        if k!=i:det=-det
        A[i],A[k]=A[k],A[i]
        det*=A[i][i]
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(n):
            if i!=j:A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    p=[row[-1] for row in A]
    assert det and min(p)>0
    assert [sum(x*y for x,y in zip(p,row)) for row in zip(*map(column,V))]==[50]+[0]*7
    print(n,'determinant',det,'weights',*p)
    return p

for left,mid in [
    ([(3,-6,-2,1),(-3,-4,4,3),(-1,3,-6,2)],[(3,4,3,4)]),
    ([(2,3,-1,-6),(1,6,-3,2),(3,-3,4,-4),(5,3,-4,0)],[])]:
    V=left+mid+[v[2:]+v[:2] for v in left[::-1]]
    assert all(sum(x*x for x in v)==50 for v in V)
    assert len(set(V))==len(V)
    p=solve(V)
    if len(V)==8:
        # A nonzero null direction of the first seven moments.
        # Cofactors of the last-row-deleted rectangular matrix.
        def det(M):
            if len(M)==1:return M[0][0]
            return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in M[1:]]) for i,x in enumerate(M[0]))
        cols=[column(v)[:7] for v in V]
        z=[(-1)**i*det(cols[:i]+cols[i+1:]) for i in range(8)]
        assert all(sum(a*b for a,b in zip(z,row))==0 for row in zip(*cols))
        assert sum(a*column(v)[7] for a,v in zip(z,V))!=0
        for sign in [-1,1]:
            t=min(x/(-sign*y) for x,y in zip(p,z) if sign*y<0)
            q=[x+t*sign*y for x,y in zip(p,z)]
            assert min(q)==0 and sum(q)==1
            print('endpoint support',sum(x>0 for x in q),'early mass',sum(x*(a*a+b*b) for x,(a,b,c,d) in zip(q,V)))
