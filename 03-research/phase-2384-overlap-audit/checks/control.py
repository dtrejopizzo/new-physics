from fractions import Fraction as F
v=F(77952581,320000000)
r=F(974,1000)
assert r**4<F('.90')
p0,p1=(1+r*v)/2,(1+v)/2
def tail(n,p,k):
    # Binomial weights relative to the mode, outward integer rounding
    a=p.numerator
    b=p.denominator-a
    mode=(n+1)*a//(a+b)
    unit=10**40
    L=H=unit
    U=T=unit*int(mode>=k)
    for step,stop in ((1,n),(-1,0)):
        i=mode
        l=h=unit
        while i!=stop:
            x,y=((n-i)*a,(i+1)*b) if step==1 else (i*b,(n-i+1)*a)
            l=l*x//y
            h=(h*x+y-1)//y
            i+=step
            L+=l
            H+=h
            if i>=k:
                U+=l
                T+=h
    return F(U,H),F(T,L)
for n,k,cap in [(100000,62116,664),(250000,155058,948)]:
    assert tail(n,p0,k)[0]>F(1,20)
    assert tail(n,p1,k)[1]<F(cap,1000)
    print(n,"power below thousandths",cap)
n,k=256000,158776
for p in [p0,p1]:
    l,h=tail(n,p,k)
    print(n,k,int(1000000*l),int(1000000*h)+1)
b,w=830,60
def V(R):
    def term(h):
        a=4/v**2*(w-h)/w**2
        r=(2*a+a*a)/30
        return r*r+(1+R**2)*r
    return (term(0)+2*sum(term(h) for h in range(1,w)))/(b-w+1)
for R in [F('.2'),F(1)]:
    print(int(V(R)*10**6)+1)
assert tail(n,p0,k)[1]<F('.05') and tail(n,p1,k)[0]>F('.95')
assert V(F('.2'))<F('.05')*F('.425')**2
assert V(F(1))/(V(F(1))+F('.375')**2)<F('.106')
