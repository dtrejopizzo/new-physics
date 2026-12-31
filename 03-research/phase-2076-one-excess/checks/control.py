from fractions import Fraction as F
def trig(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
def test(x,y):
    a,b=trig(x);c,d=trig(y)
    assert b>=d
    m=a/c if c else 0
    # Rows of the off-diagonal block of H-mG.
    r,s=(a*c-m,a*d),(b*c,b*d)
    dot=lambda u,v:sum(i*j for i,j in zip(u,v))
    assert dot(r,s)==0 and dot(r,r)<=b*b and dot(s,s)==b*b
    # Hidden f1 and v are orthonormal. Relative phase changes only
    # the inaccessible cross block. Its amplitude is b.
    assert b*(c*c+d*d)==b
    prev=a*d+b*c if a*c>b*d else 1
    assert b<=prev
    return m,b,prev
count=0
for i in range(65):
    for j in range(i+1):
        test(F(i,64),F(j,64))
        count+=1
print(count,'ordered rational pairs')
for x,y in [(0,0),(F(1,10),F(1,10)),(F(1,2),F(1,2)),(1,0),(1,1)]:
    print(x,y,*test(F(x),F(y)))
# Complex geometry. A hidden eigenmode with eigenvalue +1 and
# visible -1 leaves an infinite hidden null space.
# min max(|1-t|,|t|) attained at 1/2.
for j in range(-100,101):
    t=F(j,50)
    assert max(abs(1-t),abs(t))>=F(1,2)
print('hidden +1 and null direction, radius',F(1,2))
