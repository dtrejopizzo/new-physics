from fractions import Fraction as F
# Order L up, R up, L down, R down. Work with twice the normalized code vectors.
def hop(state,i,j):
    out=[0]*16
    for x,c in enumerate(state):
        if x>>j&1 and not x>>i&1:
            y=x^(1<<j)
            sign=(-1)**(bin(x% (1<<j)).count('1')+bin(y% (1<<i)).count('1'))
            out[y|(1<<i)]+=c*sign
    return out
def code(s):
    a=[0]*16
    for i in range(2):
        for j in range(2):
            a[(1<<i)|(4<<j)]=s**i*(-s)**j
    return a
for s in (1,-1):
    a,b=code(s),code(-s)
    for i in (0,2):
        assert [x+y for x,y in zip(hop(a,i,i+1),hop(a,i+1,i))]==[(1-i)*s*x for x in a]
    assert [2*x*(i in (5,10)) for i,x in enumerate(a)]==[x+y for x,y in zip(a,b)]
    assert [x*((i==5)-(i==10)) for i,x in enumerate(a)]==[int(i in (5,10)) for i in range(16)]
assert all(sum((1j)**(j*k) for j in range(4))==0 for k in (1,2))
assert 1-(F(22,7)/40)**2/2>F(996,1000)
print("Both CAR code columns, imbalance, phase filter and contrast floor passed")
