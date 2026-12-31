from fractions import Fraction as F
n=16500
h,k,l,x,y=map(F,('2.796','3.425','-.932','.21053','.132'))
U=((h+k)/(h*k-l*l)+h*x*x+k*y*y+2*l*x*y)/2
w=F('1.981515')
def upper(N,p,K):
    assert 0<p<1 and K>N*p+1 and K<=N
    a=p.numerator
    b=p.denominator-a
    mode=int((N+1)*p)
    unit=10**35
    total=unit
    tail=0
    for step in (-1,1):
        lo=hi=unit
        for i in range(mode,0 if step<0 else N,step):
            c,d=(i*b,(N-i+1)*a) if step<0 else ((N-i)*a,(i+1)*b)
            assert c<=d
            lo=lo*c//d
            hi=(hi*c+d-1)//d
            total+=lo
            if i+step>=K:
                tail+=hi
    return F(tail,total)
def ceil(x):
    return -(-x.numerator//x.denominator)
size=0
miss=upper(100000,F('.49'),50501)
for j,b in enumerate(map(F,('.020','.025'))):
    N=(2+j)*n
    T=U+(1-j)*w*4/17
    K=ceil((N+n*(T+b))/2)
    size=max(size,upper(N,(N+n*T)/(2*N),K))
    miss+=upper(N,(N-n*(T+F('.0497')))/(2*N),N-K+1)
    print('signs',N,'minimum positive count',K)
print('per million upper bounds',ceil(size*10**6),ceil(miss*10**6))
assert max(size,miss)<F(1,20)
