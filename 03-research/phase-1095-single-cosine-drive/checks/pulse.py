from fractions import Fraction as Q
for n in (4,16,64,128):
    for j in range(1,n+1):
        k=2*j+1
        for l in range(1,n+1):
            assert (4*l+4) not in (0,2*k,-2*k)
            assert (2*l+1==k)==(l==j)
            for a in (1,-1):
                freq=a*k-(2*l+1)
                if freq:
                    assert abs(Q(1,freq))<=Q(1,2)
                for b in (1,-1):
                    assert (freq+b*k+2*l+1==0)==(a==-b)
    print(n,2*n+1,n*n)
