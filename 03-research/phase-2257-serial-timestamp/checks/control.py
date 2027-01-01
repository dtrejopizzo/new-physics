from fractions import Fraction as F
N,q,L=100000,F(17,20),F(1)
g=F(63,100)
assert F(89,100)**2*F(96,100)*(F(83666,100000)-F(5,1000))>g
assert F(83666,100000)**2<F(7,10)
assert F(91,100)**2/(12*F(9,100))<F(4,5)
def floor_cost(d):
    # alternating Taylor bounds on 2(1-sinc(x))
    x=L/(2*2**d)
    return x*x/3-x**4/60,x*x/3-x**4/60+x**6/2520
def upper(d,h):
    k=2**d
    return floor_cost(d)[1]+48*k/(N*q*g*g*h**d*(1-L**2/(24*k*k)))
for h in (F(1),F(1,2),F(1,4),F(1,16)):
    d=0
    while N*q*L**2*h**(d+1)>8**d:
        d+=1
    b=min(range(16),key=lambda i:upper(i,h))
    print('squared transmission',h,'crossing',d,'best bound depth',b,'upper ppm',-(-upper(b,h)*10**6//1))
    assert upper(b+1,h)>upper(b,h) and 48*2**16/(N*q*g*g)>4
assert floor_cost(6)[0]>F(1,100000)>floor_cost(7)[1]
print('ten ppm infinite-data threshold: 7 bits per sector')
