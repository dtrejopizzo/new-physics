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
ks=[36,48,64,88,116,156,208,276,368]
g=F(1,25)
for k in ks:
    assert F(72,100)<=k*g/2<=F(3,4) and k%4==0
    g*=F(3,4)
for n in (56,64,72,80):
    bad=36*(1-F(63,100)**2)**(n//2)
    M=N-36*n
    for h in (10,20):
        t=F(h,500)
        low=((top-r*d*d/3)*(1-3*t*t)-4*r*F(18,1000)/9)*F(991,1000)
        c=(low+top)/2
        x=pi*g
        D=(3*(x/2)**2/2+(3*(x/2)**3+(F(13,2)*x)**3)/24)
        tv=2*R*K*(D+F(13,2)*pi*F(1,100000))
        U=F(N,M)*2*(3+R**2*top**2+t*t+4*tv)/(c*c*q*q)
        B=200*(R*(top-c)+4*tv)/c
        risk=U+B*B+4*N*R*R*bad
        print(n,h,M,n*4*sum(ks),int(bad*10**12)+1,(1-risk/L)*10**6//1)
        if n==64 and h==20: assert risk<L*F(98,100)
