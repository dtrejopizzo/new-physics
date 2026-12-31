from fractions import Fraction as F
eta=F(19,20)
eps=F(1,8192)
a=eta**6/2
h=eta**3/2+(2*eta*(1-eta))**3/4
lo,hi=h-24*eps,h+24*eps
e=F(13,250)
bias=(a/100+72*eps)/lo+F(9,2000)
cut=(F(17,24)+2*e+bias)*hi/a
v=1-F(1,200)
assert cut<v
err=bias+e
angle=F(11,100)
assert err*hi/(a*v)<angle-angle**3/6
bare=eta**2/2
bound=(bare-16*eps)**2/(bare+16*eps)
assert bound>F(11,25)>a
print('visibility threshold',cut,'sufficient',v)
print('encoded ceiling',a,'bare finite lower',bound)
