from fractions import Fraction as F
N,R,b,d,e=40000,F(3,20),F(3,100),F(1,5),F(98,100)
L=9/(1/(1-R**2)+2*(4*b*b+d*d/4)+42/(N*R**2))
q=e*F(99,100)
r=e/(2-e)
top=(1+2*r)/3
pi=F(22,7)
def turn(v,j):
    x,y,z=v
    return (x,-z,y) if j==0 else (z,y,-x)
words={((1,0,0),(0,1,0),(0,0,1)):''}
for _ in range(8):
    for a,s in list(words.items()):
        for j in (0,1):
            words.setdefault(tuple(turn(v,j) for v in a),s+'XY'[j])
K=max(map(len,words.values()))
print(len(words),K)
assert len(words)==24 and K==5
K=F(sum(map(len,words.values())),24)
print("uniform mean",K)
assert F(9,10)**2/2>F(63,100)**2
ks=[32,40,48,60,76,96,120,148,184,228,284]
rate=F(4,10**10)
us=F(1,10**6)
a=F(1,25)
g=3560*us
for k in ks+[352]:
    if k==352:
        assert a<=g
        a=g
    assert k%4==0
    assert k*(F(3,5)*a-35*us)/2>=F(34,100)
    assert k*(a+35*us)/2<=F(66,100)
    a=F(4,5)*a+25*us
assert F(9,10)*(1-(pi*F(16,100))**2/2)>F(78,100)
for n in (34,36,38,40):
    pilots=4*17*n
    M=N-pilots
    pairs=(M//2+5)//6
    stage=4*n*380+1500
    assert rate*stage<=25*us
    assert rate*(stage+pairs*380)<=g/5
    bad=68*(1-F(78,100)**2)**(n//2)
    for h in (10,20):
        t=F(h,500)
        low=((top-r*d*d/3)*(1-3*t*t)-4*r*F(18,1000)/9)*F(991,1000)
        c=(low+top)/2
        x=pi*g
        D=(3*(x/2)**2/2+(3*(x/2)**3+(F(13,2)*x)**3)/24)
        tv=2*R*K*(D+2*pi*F(11,10**6))
        U=F(N,M)*2*(3+R**2*top**2+t*t+4*tv)/(c*c*q*q)
        B=200*(R*(top-c)+4*tv)/c
        risk=U+B*B+4*N*R*R*bad
        print(n,h,pilots,M,pairs,stage*17+M//2*380,4*n*(sum(ks)+6*352),int(bad*10**12)+1,(1-risk/L)*10**6//1)
        if n==34 and h==20: assert risk<L*F(96,100)
