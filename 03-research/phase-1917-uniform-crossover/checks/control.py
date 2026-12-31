from fractions import Fraction as Q
for n in [2,3,5,10,20]:
    for u in [Q(1,8),Q(3,16),Q(1,4)]:
        t=u/n
        h,k=u/(1+u*u),1/u
        for _ in range(2*n):
            h,k=1/(t+h),1/(t+k)
        assert u/(u+h)>=Q(1,3) and u/(u+k)<=Q(1,9)
    for q in [Q(1,10**6),Q(1,10**5),Q(1,10**4)]:
        Z=sum(q**min(j,2*n) for j in range(2*n+3))
        assert (Q(1,72)-8*q/(1-q)-12*n*q**(n+1)/(1-q))/Z>=Q(1,100)
        R=q**(-2*n)
        for delta in [1/R,1/R**2]:
            a2=min(Q(1,4000**2),n*n*R*delta/2)
            assert 2*a2/(R*Z*n*n)<=delta
    print(n,'resolvent, tail and cost pass')
