from fractions import Fraction as F
T=F(560,4369)
for m in (2,4,8,16,32,64,100,1000):
    k=m//2
    n=100000//m
    var=(1+(4/T-1)/k)**2-1
    bound=4*var/n
    print(m,n,bound)
    if m==2: assert bound<F(79,1000)
    if m==1000: assert bound<F(51,10000)
for m in range(2,101):
    for j in range(1,101):
        t=F(j,100)
        k=min(m//2,(100+j-1)//j)
        groups=m//(2*k)
        assert groups>=F(m,4*k)
        assert k*t<=2 and k*t>=min(1,m*t)/3
        assert groups*(k*t)**2>=m*t*min(1,m*t)/12
for j in range(101):
    b=F(j,100)
    a=2*b/(1+b*b)
    assert b<=a and 1+b*b<=1+a*a
print('group grids',9900)
