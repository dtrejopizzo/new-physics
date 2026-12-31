from fractions import Fraction as F
T=F(135,10000)
R=F(347,100000)
assert 64/T<4800 and 2*8*1050/T**2<93000000
assert T+R+F(34,10000)<F(1,49)
assert max(F(n)-F(n*n,6) for n in range(7))==F(3,2)
load=F(3,4)+F(9,2)
read=(F(3,2)+F(15,16))/2
err=4*800*F(2,100000)*(load*T+read*R)
assert err<F(481,100000)
assert (1-F(26,10**6))**3-F(481,100000)-F(4,1000)>F(99,100)
assert 204/(2*F(22,7)*T)>2000
print('colored response upper',err,'overhead',T+R+F(34,10000),'gain > .99')
