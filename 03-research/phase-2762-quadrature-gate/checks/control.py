from fractions import Fraction as F
from math import factorial
L=F(19,2)
def expup(x):
    return sum(x**j/factorial(j) for j in range(60))+2*x**60/factorial(60)
def atan(n):return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(12))
pi=16*atan(5)-4*atan(239)
assert F('3.14159')<pi-F(1,10**15)<pi+F(1,10**15)<F('3.14160')
for first in [1,2]:
    t=0
    for j in range(first,8,2):
        k=F('3.14160')*j/(2*L)
        t+=k*k*(1+1/(1+k*k))/4
    cost2=2*expup(L)**2*t/L/(2*F('3.14159'))**2
    print('squared energy bound below',int(cost2)+1)
    assert cost2<920**2
x=F('3.14160')**2*7/(2*L)
c=(expup(x)+1/sum(x**j/factorial(j) for j in range(20)))/2
print('raw overlap floor millionths',int(10**6/(2*c)))
assert 1/(2*c)>F('.0262')
assert F('.8')*F('.332')*F('.026')>F('.0069')
w=F('.0016')
def gain(H):
    return F('.30239')/2*(2*F('.81768')*H*w-F('.96')*w*w)/(1+w*w)-F(1,10**15)
print('gain floor in 1e-10 units',int(gain(F('.0069'))*10**10))
assert gain(F('.001'))>0
def prob(p,above):
    n=90000
    mode=(n+1)*p//100000
    total=[0,0];event=[0,0]
    for direction in (1,-1):
        a=b=10**32
        for i in range(mode,n+1 if direction==1 else -1,direction):
            if direction==1 or i!=mode:
                total[0]+=a;total[1]+=b
                if (i>=45356)==above:
                    event[0]+=a;event[1]+=b
            if direction==1:num,den=(n-i)*p,(i+1)*(100000-p)
            else:num,den=i*(100000-p),(n-i+1)*p
            a=a*num//den;b=(b*num+den-1)//den
    upper=event[1]*10**8//total[0]+1
    print('upper error in 1e-8 units',upper)
    assert upper<5000000
prob(50110,True)
prob(50680,False)
