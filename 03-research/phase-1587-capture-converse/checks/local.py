from fractions import Fraction as F
def f(p):
 return 1/p+1/(1-p)
cap=F(8,3)
chord=f(F(3,8))/3+(f(F(1,8))+f(F(5,8)))/12
assert chord<cap and f(F(1,4))/2==cap
assert F(4,3)*2/20/16==F(1,120)
kl=90*F(107,1000)**2
fi=4*F(111,1000)**2*120*3/16
assert kl>F(103,100) and fi>F(110,100)
n=0
for i in range(-20,21):
 p=F(3,8)+F(i,160)
 for j in range(21-abs(i)):
    d=F(j,80)
    assert f(p)/3+(f(p+d)+f(p-d))/12<=cap
    n+=1
print('chord',chord,'grid',n,'KL',kl,'Fisher',fi)
