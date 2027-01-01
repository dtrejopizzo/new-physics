from fractions import Fraction as F
a,b,c=F(81,100),F(1,4),F(7,10)
w=a*(1-c)/(a+c*(1-a))
p=c*(1-a)/(a+c*(1-a))
assert 0<p<F(1,3)
def gram_test(t):
    # largest eigenvalue in the symmetric block <= antisymmetric one
    L=c*(1-t)
    assert L>=t and (L-t)*(L-F(3,10)*(1-t))>=F(4,25)*t*(1-t)
    return L
v=gram_test(p)
assert v==p*a+(1-p)*a*c==(1-w)*a==w*c+(1-w)*a*c
base=gram_test(F(1,3))
assert (a+2*a*b)/3<base<v
assert (1-w)*a*c<v
print('early or fixed',base,'adaptive',v,'early probability',w,'dual fast mass',p)
print('relative Fisher gain floor percent',100*(v/base-1)//1)
