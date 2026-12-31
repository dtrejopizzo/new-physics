from fractions import Fraction as F
from math import factorial
def expupper(x):
    return sum(x**j/factorial(j) for j in range(14))+x**14/factorial(14)/(1-abs(x)/15)
e=F('.955')
l=F('.715')
assert l**784 < 1
assert (1-l)**784 >= F('.99')**98000 and 784*l<980
R=F('.35')
a=F(1,4)
u=l**2*R**2
var=(1-F('.9')*e)/(4000*F('.9')*e)
lo=F('.99')**2/(2*F('414.14'))
for m,s in [(8,F('.65')),(16,F(1)),(784,F(16))]:
    x=1/(4*s)
    ch=(expupper(x)+expupper(-x))/2
    num=a+s/m+(a+u)*(expupper(x)-1)/2+(m-1)*u*(ch-1)/2
    risk=num/(784*(e*l)**2)+R**2*var
    cap={8:1157,16:1022,784:760}[m]
    assert risk<F(cap,10**6)<lo
    print(m, "risk below",cap,"millionths")
    assert risk<lo
