from fractions import Fraction as F
pi=F('3.14')
for gap,cuts in [(2,1),(4,19999)]:
    t=s=F(1)
    for j in range(1,61):
        t*=pi*gap/j
        s+=t
    u=1/s
    bound=cuts*(u/(pi*(1-u*u)))**2
    print('gap',gap,'cuts',cuts,'TV upper trillionths',-(-bound*10**12//1))
    assert bound<(F(4,10**7) if gap==2 else F(3,10**8))
