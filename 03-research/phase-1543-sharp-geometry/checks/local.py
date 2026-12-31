from fractions import Fraction as F
# All angles divided by pi and energies divided by pi squared.
N=24
count=0
for i in range(1,N//2+1):
    a=F(i,N)
    for j in range(6*N+1):
        m=F(j,N)
        dist=abs(m-round(m))
        if dist>=a:
            continue
        v=(a-m)*(2+a+m) if m<a else a*a-dist*dist
        def increment(n):
            r=abs(m-n)
            return (round(r)+a)**2-r*r
        assert min(increment(n) for n in range(-10,11) if n)!=0
        assert min(increment(n) for n in range(-10,11) if n)==v
        assert m*m+v-a*a>=v/(1+a)
        count+=1
print('interior forbidden means checked',count,'signed windings 1 to 10')
a=F(1,3)
k=F(4,5)
m=(1-k)/k
v=(a-m)*(2+a+m)
assert m==F(1,4) and m*m+(1-k)*v==F(19,180)<a*a
print('metric example in pi squared units',m*m+(1-k)*v,'constant',a*a)
