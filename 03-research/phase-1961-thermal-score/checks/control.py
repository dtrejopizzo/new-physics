from fractions import Fraction as Q
count=0
for i in range(10):
    b=Q(i,10)
    c=Q(1,3)
    for j in range(-10,11):
        z=Q(j,10)
        for k in range(-10,11):
            x=Q(k,10)
            if x*x+z*z>1:
                continue
            w=(z+b)/(1+b*z)
            a=c*c/(1-b*b)
            v2=a*(1-w*w)
            t=c*x/(1+b*z)
            assert t*t<=v2<1
            assert 1+v2/3-w*w/(1-v2)>=(1-2*a/3)*(1-w*w)
            assert 1-w*w/(1-v2)>=(1-a)*(1-w*w)
            assert (1-x*x-b*b*z*z)/(1+b*z)>=(1-b)*(1-x*x)
            assert (1-b*z)-x*x/(1+b*z)==(1-x*x-b*b*z*z)/(1+b*z)
            count+=1
assert 2*(Q(10,9)-Q(2,3))==Q(8,9)<1
print(count,"rational disk controls passed")
