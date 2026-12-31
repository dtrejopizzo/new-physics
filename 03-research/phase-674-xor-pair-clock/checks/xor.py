from fractions import Fraction as F
def prod(a,b):
    x,y=a
    z,t=b
    return x*z-y*t,x*t+y*z
def w(i):return (-1,2) if i==0 else (1,0)
park=[0]*8
for d in range(8):
    reps=[i for i in range(8) if not d or 1<=((i^d)-i)%8<=3 or (((i^d)-i)%8==4 and i<4)]
    for i in reps:
        if d: park[i^d]+=1
        for j in reps:
            vals=[]
            for x in range(8):
                a,b=prod(w(i^x),w(i^d^x))
                vals.append(prod((a,-b),prod(w(j^x),w(j^d^x))))
            assert sum(t[0] for t in vals)==(16 if d else 32)*(i==j)
            assert sum(t[1] for t in vals)==0
assert sum(park)==28 and max(park)==4
print('parking counts',park)
B=2304
p=(F(B,3)-F(2,9)*(1-F(-1,2)**B))/B
V=56+56*p
assert V>F('74.66')
for a in (F(1,50),F(1,20),F(1,10)):
    var=V+56*p*a
    risk=F(43,42)*(F(1,4)+126**2*var/(V*(1-a))**2)/(F(1,4)+F(126**2,56))
    print(a,'ratio ceiling in thousandths',-(-risk*1000//1))
pulses=3*28+36+7*(10+4)+12
assert pulses==230
print('total pulses',pulses)
