from fractions import Fraction as Q
count=0
for i in range(1,10):
    r=Q(i,10)
    a,c=(1+r)/2,(1-r)/2
    q=c*c
    for j in range(1,10):
        t=Q(j,10)
        d=(q+t*c*a)/(a+t*c)
        p=a*d
        h=a*(q-d*d)/(r*d)
        for k in range(1,10):
            x=Q(k,10)
            y=1-x
            l,v=y+h*x,x+h*y
            B=(1+h)**2*x*y/(l*v)
            assert 0<B<=1 and (B==1)==(x==y)
            u=t*t*B
            up=(p-q*h)*x+q*u*l
            low=(q-p*h)*y-q*u*l
            assert up>0 and up*low==q*q*u*(1-u)*l*l
            assert (p-q)**2*x*y==(c*(a-d)/(1+h))**2*u*l*v
            count+=1
print("exact pair tests", count)
h=Q(2,5)
assert (1+2*h)/(2+h)==Q(3,4)
B=(1+h)**2*2/((1+2*h)*(2+h))
assert B==Q(49,54) and B>Q(19,20)**2
# log(2)>2/3 from atanh series, log(4/3)<1/3
assert Q(3,32)<Q(1,10)
floor=(5+Q(19,20)*(1-Q(1,90)))/10
assert floor>Q(594,1000)-Q(1,10000)
assert B>Q(119,125)**2
floor=(5+Q(119,125)*(1-Q(1,90)))/10
assert floor>Q(594,1000)
print("limiting success above",floor)
