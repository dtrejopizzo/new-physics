from fractions import Fraction as Q

def gain(b, r, w):
    return b * (1+r)**2 * w / (1+r*w)

a, b, c = Q(8,3), Q(5,6), Q(3,2)
assert a+b+c == 5 and a*c == 4 and 25-4*a*c == 9
for n in (100, 1000, 10000):
    h = (a+n*b)/n**2
    q = c/(1-h)
    assert 0 < h < 1 and a/n**2+b/n+c/q == 1
    upper = a+b+h+(c*(1+1/q)-2)**2*q/c+b*q/n
    lower = gain(a,Q(1,n*n),Q(5,8))+gain(b,Q(1,n),1)+gain(c,1/q,Q(3,8))
    assert Q(11,5) < 6-upper <= 6-lower < Q(12,5)
    print(n, 6-upper, 6-lower)
