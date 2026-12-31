from fractions import Fraction as F
c=F(49,50)**3
g=F(43,125)
def above(s,target):
    a=c*s*s
    d=2*s-1
    x=(target-F(1,2))/(a*g)
    return (1-d*d)*(F(1,2)-x)+a*x*(1-x)>0
s=F(878,1000)
d=2*s-1
assert c*s*s*g<F(1,4) and 2*d*d>c*s*s*(1+d*d)
def bracket(test):
    lo,hi=878000000,1000000000
    while hi-lo>1:
        mid=(hi+lo)//2
        if test(F(mid,10**9)):hi=mid
        else:lo=mid
    print(lo,hi)
print('s threshold in billionths')
bracket(lambda u:above(u,F(3,4)))
for s in (F('.94'),F('.943'),F('.944')):
    l,h=750000,900000
    while h-l>1:
        m=(h+l)//2
        if above(s,F(m,10**6)):l=m
        else:h=m
    # 50000 trials, round second moment up in blocks
    k=1+F(16,3)*(F(h,10**6)-F(3,4))**2
    assert above(s,F(l,10**6)) and not above(s,F(h,10**6))
    print(s,'win ppm',l,h,'power upper ppm')
    a,b=0,10**6
    factor=-(-k**500*10**12//1)
    m2=F(factor,10**12)**100
    assert m2<10**6
    while b-a>1:
        m=(a+b)//2
        if m*m>=m2*10**6:b=m
        else:a=m
    print(b)
# Bound power by the upper binomial tail plus the likelihood cap on its complement.
def up(x,y):return (x+y-1)//y
n=50000
scale=10**30
for s in map(F,('.94','.943','.944','.95','.952')):
    j=750000
    while above(s,F(j,10**6)): j+=1
    assert j<800000
    # upper-rounded tail via backwards recursion normalized at a mode
    mode=(n+1)*j//10**6
    den=scale
    z=scale
    for i in range(mode,0,-1):
        z=z*i*(10**6-j)//((n-i+1)*j)
        den+=z
    z=scale
    tail=0
    cut=37950
    if mode>cut:
        print("cut below mode, unused",s,j)
        continue
    low=scale
    for i in range(mode,n):
        top=(n-i)*j
        bot=(i+1)*(10**6-j)
        z=up(z*top,bot)
        low=low*top//bot
        den+=low
        if i+1>cut:tail+=z
    # combined powers in blocks avoid rounding up tiny factors
    lr=F(j,750000)**759*F(10**6-j,250000)**241
    bound=F(tail,den)+F(up(lr.numerator*scale,lr.denominator),scale)**50/10**6
    print('tail bound',s,j,up(bound.numerator*10**6,bound.denominator))
