from fractions import Fraction as F
m=5770
r=F(54,1000)
assert F(96,100)*r*r*64*m/42>24
assert 42/(64*F(m))<F(11,1000)**2
tail=6400000/F(27,10)**24
for label,cost in [('independent',F(100000,40000)*(r+F(11,1000))**2),('selected',F(9,10)*(2*r)**2)]:
    bound=F('3.929')+tail+cost
    assert bound<F('3.94')
    print(label,'scaled upper in millionths',(bound*10**6).__ceil__())
