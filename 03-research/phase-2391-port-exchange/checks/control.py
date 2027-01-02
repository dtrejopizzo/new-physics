from fractions import Fraction as F
for i in range(101):
    q=F(i,100)
    for c in (2*q-1,max(0,2*q-1),q*q,1):
        a,b,d=(1+2*q+c)/4,(1-c)*F(1,4),(1-2*q+c)/4
        assert min(a,b,d)>=0 and a+2*b+d==1 and a-d==q and a-2*b+d==c
for i in (0,1,1,2):
    for j in (0,1,1,2):
        assert sum(1j**((k*(i-j))%4) for k in range(4))==4*(i==j)
x=F(1,5)
upper=64/(25000*F(3,5)**2*(1-x*x/2)**2)
lower=(x-x**3/6)**2
assert upper<F('.0075') and lower>F('.039')
assert F('.4')+F('.6')*F('.001')**2<F('.5')
print('exchange upper',upper,'fixed lower',lower)
