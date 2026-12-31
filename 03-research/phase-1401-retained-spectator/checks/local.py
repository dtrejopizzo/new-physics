from fractions import Fraction as F
for i in range(-9,10):
    r=F(i,10)
    for j in range(21):
        s=F(j,20)
        P,A,B=(1+r)**2/8,(1-r*r)/8,(1-r)**2/8
        b,C,D2=B*(1-s)+A*s,B*s+A*(1-s),(B-A)**2*s*(1-s)
        T=A+b+C-D2/(2*C)
        l2=1-D2/(2*C*T)
        assert (A+b+C)/T+l2==2
        assert D2/T+2*C*l2==2*C
        assert D2/T**2+l2*l2<=F(3,2)
        q=P+C
        J=P+D2/T+C*l2
        assert J==q+D2/(2*T)
        if (i,j)==(-9,5):
            w,n,K=550,100000,2
            x=J/q/(1+w/(n*J))
            y=J/q*(1-F(K,w))/(1+2*K*abs(r)/((1-abs(r)**3)*w))
            print('q J',q,J,'relative lower bounds',x,y)
            assert min(x,y)>F(131,100)
print('399 exact score parameter cases')
