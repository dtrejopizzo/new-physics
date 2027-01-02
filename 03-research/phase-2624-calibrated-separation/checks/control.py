from fractions import Fraction as F
w,b=F(8,25),F(16,25)
def metric(w,b):
    pair=w*w*(1-w)*b*b/4
    triple=w**3*b*b/(2+b)
    return pair+triple,2*pair+triple
s,j=metric(w,b)
assert metric(1,b)[0]==metric(1,b)[1]
assert metric(0,b)==(0,0)
# normalized pair posterior information inequality on the extremal circle
h=b/2
for i in range(-1000,1001):
    x=h*i/1000
    assert (h*h-x*x)/(1+x)==h*h*(1-x)-(1-h*h)*x*x/(1+x)
for label,g in [('separate',s),('joint',j)]:
    C=F(4,3)/g
    print(label,'metric',g,'scaled risk',C,'unit drift',C+1)
print('risk reduction ppm floor',int((1-s/j)*10**6))
# 8333 standards and 8333 signals cost 99996 electrons
N=F(8333,2)
for g in s,j:
    z=F(2,3)/(N*g)
    print('zero drift finite lower',2*z/(1+z))
