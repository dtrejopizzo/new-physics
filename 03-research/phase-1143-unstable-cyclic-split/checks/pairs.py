from fractions import Fraction as Q
for d in (9,15,31):
    m=(d*d+d+4)//2
    assert 2*m-1==d*d+d+3
    g=Q(1,2**(d+m))
    k=g**3/m
    xi=2*(m-1)*k
    assert g**4<xi<2*g**3
    levels=[g]
    for j in range(1,m):
        f=Q(1,2**(d+j))
        assert (f+k)*(f-k)==f*f-k*k
        levels.extend([f+k,f-k])
    assert len(set(levels))==2*m-1 and min(levels)==g
    assert (2*m-2)*Q(1,2*m)+Q(1,m)==1
    print(d,m,len(levels),'distinct levels')
