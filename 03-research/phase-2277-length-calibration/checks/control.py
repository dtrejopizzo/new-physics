from fractions import Fraction as Q
g=Q(1,64)
assert max(2*g*g,18*g**6)<Q(1,8)
for k in range(21):
    # rho = N^-r, J = N^j
    r=Q(k,40)
    j=min(Q(1,5),(1+4*r)/9)
    s=(1-3*j)/2
    assert min(s,(2*r+s)/3)==j
    assert (j==Q(1,5))==(r>=Q(1,5))
def circle(t):
    return 2*t/(1+t*t),(1-t*t)/(1+t*t)
a,b=circle(Q(1,16))
c,d=circle(Q(1,12))
w=a/c
assert Q(1,2)<w<1 and a==w*c and a*b!=w*c*d
assert b*b+a*a==d*d+c*c==1 and c<Q(1,5)
print('21 exponent checks, KL bounds, first contrast',a,'second contrast gap',2*a*(b-d))
