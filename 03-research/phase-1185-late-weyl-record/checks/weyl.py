from fractions import Fraction as F
# XOR translations, characters, cosets and branch fractions.
for D in (2,4,8,16):
    for a in range(D):
        for b in range(D):
            assert sum((-1)**(bin((a^b)&x).count("1")) for x in range(D))==D*(a==b)
    m=1
    while m<D:
        A=set(range(m))
        B={x^m for x in A}
        assert A.isdisjoint(B)
        hits=0
        for shift in range(D):
            image={x^shift for x in A}
            assert image==B or image.isdisjoint(B)
            if image==B:
                hits+=D-(shift==0)
        assert hits==m*D
        print('D memory fraction',D,m,F(hits,D*D-1))
        m*=2
N=100000
n=N//2
P=F(1,4)
eta=P*F(1999,2000)
g=F(999,1000)
assert n*(1-g)**2 <= (1+g)**2
scale=N*P/4
err=scale*4*N*F(12,4**48)
assert err<F(1,10**18)
root=F(11179,100)
assert root**2>n*eta+1
hi=scale*2/g**2*(1/((n+1)*eta)-2/((n*eta+1)*root)+12/((n+1)*(n+2)*eta**2))+err
def lower(d,R,m):
    q=R**2/(m+2)
    s=2*q*R**2/(m+3)
    prior=4*m*(m+1)/(R**2*(m-1))+6+9*q/4
    return (1-q/4)**2/(1-d/(1+R)+s/(4*(1-R))+prior/(N*P))-err
for dim in (1,2):
    lo=max(lower(1-F(4*dim,15),F(1,8),3),scale*4/(N*P*F(4*dim,15)*F(8,7)+1536)-err)
    print('memory',dim,'lower ppm floor',int(lo*10**6))
    assert lo>hi
    if dim==1:
        assert lo>F(5,2)*hi
print('upper ppm ceil',int(hi*10**6)+1)
