from fractions import Fraction as F
a,b,c=F(3,4),F(1,4),F(9,4)
assert c*c*F(8,9)/(8*a*b)==3
assert (F(3,2)-F(21,16))*F(8,9)==F(1,6)
for i in range(1001):
    w=F(i,1000)
    assert a+3-2*c*(1-w)+c*c*w*(1-w)/3==F(63,16)*w-F(27,16)*(w-F(2,3))**2
    assert (1-w)*b/a+w*a/b-w*(1-w)/(a*b)==(w-b)**2/(a*b)
assert 12*a*b/9/F(3,8)==F(2,3)
print('1001 tangent and slack identities each, singular threshold, rate constants OK')
