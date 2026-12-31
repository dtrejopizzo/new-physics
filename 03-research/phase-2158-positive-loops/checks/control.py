from fractions import Fraction as F
N,R,b,d,e=40000,F(3,20),F(3,100),F(1,5),F(98,100)
L=9/(1/(1-R**2)+2*(4*b*b+d*d/4)+42/(N*R**2))
q=e*F(99,100)
r=e/(2-e)
top=(1+2*r)/3
pi=F(22,7)
for h,z,w,g in [(15,9,18,5),(15,9,18,7),(15,9,18,10),(20,9,18,5)]:
    t=F(2*h,1000)
    low=((top-r*d*d/3)*(1-3*t*t)-4*r*F(w,1000)/9)*(1-F(z,1000))
    c=(low+top)/2
    def bound(m):
        x=pi*F(g,1000)
        return ((m-1)*(2*x/m)**2/2+((m-1)*(2*x/m)**3+(6*x+2*x/m)**3)/(6*m))
    tv=2*R*max(map(bound,(2,3,4)))
    U=2*(3+R**2*top**2+t*t+4*tv)/(c*c*q*q)
    B=200*(R*(top-c)+4*tv)/c
    gain=1-(U+B*B)/L
    print(h,z,w,g,'savings ppm floor',gain*10**6//1)
    if g==5: assert gain>F(1,10)
# Signs for the toggled generators, in chronological order.
for m in (2,3,4):
    word='X'+'T'*m+'YXY'
    def toggle(seq):
        x=y=1
        out=[]
        for a in seq:
            out.append((a,x if a=='X' else y))
            if a=='X':y=-y
            if a=='Y':x=-x
        assert x==y==1
        return out
    v=toggle(word)
    assert toggle(word[::-1])==v[::-1]
    assert [sum(s for a,s in v if a==b) for b in 'XYT']==[0,0,-m]
    print(m,word,word[::-1],len(word)+1)
