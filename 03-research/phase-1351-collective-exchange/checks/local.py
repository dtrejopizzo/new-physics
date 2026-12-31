from fractions import Fraction as F
from math import comb,factorial
x=F(9,1024)
half=(x-F(1,256))/2
cross=x*(F(2,3)+F(1,32))/4
def test(b,eta,t,sides):
    n=200000//b
    v=(1/(9*eta**2)+2*(b-2)*cross/eta)/comb(b,2)
    cap=1/(2*eta**2)+x
    e=n*t*t/(2*(v+cap*t/3))
    assert sum(e**j/factorial(j) for j in range(25))>100*sides
    radius=t if sides==2 else (half+t)/2
    assert radius<half
    print('width',b,'survival',eta,'blocks',n,'radius',radius,'exponent',e)
test(3,F(1),F(237,100000),1)
test(4,F(1),F(21,10000),2)
test(8,F(4,5),F(198,100000),2)
