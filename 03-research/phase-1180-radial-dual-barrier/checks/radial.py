from fractions import Fraction as F
k=F(3,4)
a=F(5303,10000)
assert 2*a*a<k*k and F(2828,1000)**2<8
f=F(0)
for j in range(2100):
    h=F(j,10)
    c=min(x*(2*a-x)/k for x in (f,f+F(1,80)))
    v=4*h/3-4*f/k
    assert min(c,v)>=0
    bound=c*(F(1,27)+v/(F(9,2)*(210-h)))
    lo,hi=-1,1250
    while hi-lo>1:
        i=(lo+hi)//2
        if (F(1,6)-F(i,10000)/k)**2<=bound:
            hi=i
        else:
            lo=i
    s=F(hi,10000)
    assert (F(1,6)-s/k)**2<=bound
    if not s:
        print('constant tail',h,f)
        break
    f+=s/10
else:
    raise AssertionError
D=[F(0)]*101
E=[F(0)]*100
A=F(161,10)
b=F(106,100)
assert 4*b*b<F(9,2) and 2*b*A<18*F(23,2)
for i in range(100):
    for j,w in enumerate((7,32,12,32,7)):
        s=F(j,4)
        z=(i-60+s)/20
        r=F(29,2)+z
        x=A+b*min(z,0)
        g=2*b*x if i<60 else F(0)
        W=F(2828,1000)+4*(x*x-A*A)/3+g*r/3-k*r*r/2-g*g/27-F(1,100)
        t=W*w/1800
        D[i]+=t*(1-s)**2
        D[i+1]+=t*s*s
        E[i]+=t*s*(1-s)
    D[i]-=80/k
    D[i+1]-=80/k
    E[i]+=80/k
for i in range(1,100):
    p=D[i] if i==1 else D[i]-E[i-1]**2/p
    if p>0:
        print('positive pivot',i,'width above',A*A,'margin 1/100')
        break
    assert p<0
else:
    raise AssertionError
