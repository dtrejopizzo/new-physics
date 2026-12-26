"""Rational examples from ID7 and ID13. No file inputs, simulation or fitting."""
from fractions import Fraction as Q
from math import comb, sqrt, exp


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def moment_test(m):
    n = 2*m-1
    laws = [[(Q(comb(n,j),2**(n-1)),Q(2*j-n,n))
             for j in range(side,n+1,2)] for side in range(2)]
    def integrate(f):
        return [sum(w*f(x) for w,x in law) for law in laws]
    check(integrate(lambda x: x) == [0,0], 'mean')
    check(integrate(lambda x: 1) == [1,1], 'mass')
    for j in range(n):
        a,b = integrate(lambda x: x**j)
        check(a == b, 'matching moments')
    a,b = integrate(lambda x: x**n)
    check(a != b, 'separation')
    c = 1-Q(1,n)
    u,v = integrate(lambda x: abs(x-c))
    check(v>u, 'biased contrast')
    print('m',m,'first distinct Fisher order',n-2,'moment difference',b-a,
          'prior for +', (1-c)/2,'success difference',(v-u)/2)


def oblique():
    q = Q
    rows = [(q(2,5), (q(1,2),q(1,2),0)),
            (q(1,10),(-q(1,2),q(1,2),0)),
            (q(1,4),(-q(3,10),-q(1,2),q(2,5))),
            (q(1,4),(-q(3,10),-q(1,2),-q(2,5)))]
    check(sum(w for w,v in rows) == 1, 'normalization')
    for w,v in rows:
        check(w>0 and sum(x*x for x in v) == q(1,2), 'radius')
    idx = range(3)
    check(all(sum(w*v[j] for w,v in rows)==0 for j in idx), 'centred')
    p = sum(w*(1+abs(v[1])) for w,v in rows)/2
    target = ((17,15,0),(15,16,0),(0,0,8))
    f = [[sum(w*v[i]*v[j] for w,v in rows) for j in idx] for i in idx]
    for i in idx:
        for j in idx:
            check(100*f[i][j] == target[i][j]+9*(i==j==1), 'target')
    check(p==q(3,4) and 17*16>15**2, 'contrast and positivity')
    print('F times 100',[[int(100*x) for x in row] for row in f])
    print('success',p,'squared survival parameter',1-sum(f[i][i] for i in idx))


def sampling():
    eps = .00031
    b = sqrt(sum((sqrt(3)*eps/sqrt(w-eps)+w*eps/(2*(w-eps)**1.5))**2
                 for w in (.068,.361,.139,.429)))
    prob = 128*exp(-2*10**8*.00021**2)
    check(b<.0037 and prob<.019,'sampling design')
    print('binary64 nominal singular tolerance %.8f family tail %.8f' % (b,prob))


for m in range(2,9):
    moment_test(m)
oblique()
sampling()
print('PASS')
