from fractions import Fraction as Q
for r in (1,2,4,8,16):
    m=4*r+1
    a=[1]
    for _ in range(m):
        b=[0]*(len(a)+3)
        for i,x in enumerate(a):
            for j in range(4):
                b[i+j]+=x
        a=b
    for l in range(m):
        moments=[sum(a[k]*(k+1)**l for k in range(j,len(a),4)) for j in range(4)]
        assert len(set(moments))==1
        if not l: assert moments[0]==4**(m-1)
    assert len(a)<=16*r and Q(3*256,1600)<Q(1,2)
    assert sum(Q(8,64*j*j) for j in range(1,2*r+1))<Q(1,4)
    print(r,m,len(a),len(a)**2)
