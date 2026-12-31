from fractions import Fraction as F
def design(l,m,y,z):
    v=(1-m)*(m-l)
    assert y+z+v==1-m*m
    pole=(m-l)/(1-l)
    r=z/(y+z)
    # coordinates on ring in units of its radius, average over the mirror pair
    assert r/(1+r)-(1/(1+r))*r==0
    assert (1-pole)*(1-l*l)*(r+r*r)/(1+r)==z
    assert (1-pole)*(1-l*l)*(1-r*r)/(1+r)==y
    assert pole+(1-pole)*l==m and pole+(1-pole)*l*l-m*m==v
    a=(1/v+1/y)/2
    b=2/z
    risk=(2*a+b)*286/100000/F(49,50)**2
    print("cap",l,"pole",pole,"cost",a+b,"risk upper",risk)
    return a+b,risk
assert design(-F(1,4),F(0),F(1,4),F(1,2))[0]==8
c,risk=design(F(0),F(1,4),F(1,4),F(1,2))
assert c==F(26,3) and risk<F(4,100)
# Alternating series bounds on cos(2A)
def co(x,k):
    term=s=F(1)
    for j in range(1,k+1):
        term*=-x*x/(2*j*(2*j-1))
        s+=term
    return s
assert co(F(18234,10000),9)>-F(1,4)>co(F(18236,10000),10)
print('A between .9117 and .9118; time in ns between 1.4117 and 1.4118 for stated caps')
