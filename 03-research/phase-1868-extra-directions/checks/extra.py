from fractions import Fraction as Q
count=0
for d in range(3,21):
    for i in range(1,100):
        x=Q(i,100)
        u=x*(1-x)/4
        t=1+x*x+u
        z=t*(1+x)/(t+2*x)
        b=z*(1+x)-1-x*x
        assert x*x<min((1+x)/2,z*z) and u<1-x*x
        assert z*z+u-2*b+b*b/u==t*t/(t+2*x)<1
        L=(d-1)*x*x
        assert L<d-1 and 1+L+u-t*t/(t+2*x)>L+u
        count+=1
print("rational controls",count)
x=Q(3,4)
L=2*x*x
t=1+x*x+Q(1,100)
assert L>1
print("d=3 m=1 L",L,"u=1/100 gap at least",1-t*t/(t+2*x))
