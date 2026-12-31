from fractions import Fraction as F
M=F(1017,1000)
assert 1+(F(1,10)-F(5,144))/4<M
assert F(259,1000)*F(169,1000)>F(209,1000)**2
assert F(54,1000)+M*M*F(261,1000)<F(1,2)
def poly(b,g,r):
    p=b+g*F(209,1000)*M*M*(1+r)/2
    u=b+g*F(216,1000)
    return p*(1-p)-M**4*u*(1-u)*(1-r*r)/2
def bern(f):
    a,c=f(0),f(1)
    return [a,2*f(F(1,2))-(a+c)/2,c]
def mat(r):
    return [bern(lambda y:bern(lambda x:poly(F(28+26*x,1000),F(9+y,10),r))[i]) for i in range(3)]
lo,zero,hi=map(mat,(-1,0,1))
for i in range(3):
    for j in range(3):
        c=zero[i][j]
        b=(hi[i][j]-lo[i][j])/2
        a=(hi[i][j]+lo[i][j])/2-c
        assert a>0
        lower=c-b*b/(4*a)
        print(i,j,'lower millionths',lower*10**6//1)
        assert lower>F(1,1000)
assert F(996,998)<F(9991,10000)**2
assert F(28*226,10**6)>F(6,1000)
assert F(12,1000)*F(9,40000)**2>F(6,10**10)
