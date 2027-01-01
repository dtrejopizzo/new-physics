from fractions import Fraction as F
def verify(J,r):
    path=[(0,0)]
    for i in range(J):
        anchor=i+1+r if i<J//2 else i-r
        sign=1 if anchor>i else -1
        for j in (i,i+1):
            left,right=sorted((anchor,j))
            assert 0<=left<right<=J and r<=right-left<=r+1
            path.append((left,right))
        # Formal prefix masses. Difference must isolate exactly one cell.
        def interval(j):
            return {j:-sign,anchor:sign}
        delta=interval(i)
        for k,v in interval(i+1).items():
            delta[k]=delta.get(k,0)-v
        assert {k:sign*v for k,v in delta.items() if v}=={i:-1,i+1:1}
    path.append((0,0))
    return F(sum(abs(a-c)+abs(b-d) for (a,b),(c,d) in zip(path,path[1:])),J)
for J in (8,16,32,64,128,256):
    worst=max(verify(J,r) for r in range(1,J//4+1))
    assert worst<=12
    print('bins',J,'blocks',2*J,'max normalized local travel',worst)
for m in range(1,9):
    a=F(1,2*m+4)
    b=F(1,2*m+5)
    assert (2*m+2)*a-1==-2*a and (2*m+3)*b-1==-2*b
    assert (1+a)*b==a
print('spacing crossover verified through order eight')
for J in (16,32,64,128,256):
    # rational sector lengths for geometric control only
    ends=[F(0),F(2,5),F(3,5),F(1)]
    path=[(0,0),(0,F(1,5*J))]
    for s,t in zip(ends,ends[1:]):
        step=(t-s)/J
        for i in range(J-1):
            for j in (i,i+1):
                path.append((s+j*step,s+(i+2)*step))
    assert all(a<=c and b<=d for (a,b),(c,d) in zip(path,path[1:]))
    path.append((0,0))
    assert sum(abs(a-c)+abs(b-d) for (a,b),(c,d) in zip(path,path[1:]))==4-F(4,5*J)
print('monotone scan geometry verified')
