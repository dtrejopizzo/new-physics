from fractions import Fraction as F

def atan(x):
    terms=[F((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(21)]
    return sum(terms[:-1]),sum(terms)

a,b=atan(5)
x,y=atan(239)
lo,hi=16*a-4*y,16*b-4*x
assert 3<lo<hi<4
scale=10**10
def fmt(n):
    return "%d.%010d"%divmod(n,scale)
def up(x):
    return -((-x*scale)//1)

for d in (4,10):
    prior_upper=4*hi**2/d**2
    var_upper=d**2*(F(1,12)-1/(2*hi**2))
    lower=F(1,16)/(prior_upper+F(9,2))
    upper=F(1,16)/(1/var_upper+F(9,2))
    assert 0<lower<upper
    print("D=%d: %s < V < %s, gap <= %s"%(d,fmt(lower*scale//1),fmt(up(upper)),fmt(up(upper)-lower*scale//1)))
count=0
for n in range(2,42):
    for m in range(1,n):
        alpha=F(m,n)
        c=1-alpha
        for i in range(21):
            beta=c*i/20
            eps=beta**2/(alpha*c)
            assert 4+4*eps-4*(c-beta)**2/c==4*(alpha+beta)**2/alpha
            count+=1
print(count,"projection identities")
