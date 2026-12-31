from fractions import Fraction as Q
n=0
for i in range(1,11):
    r=Q(i,10)
    for e in [Q(j,10) for j in range(11)]+[2*r/(1+r),2*r/(1+2*r)]:
        b=1-e
        k=r-e*(1+r)/2
        U=1/(1+r*b)
        W=1/(1+max(Q(0),k))
        assert (W>U)==(r<1 and 0<e<1)
        x=e/(2*b*r) if b else Q(1)
        a=Q(1) if x>=1 else (1-e*e/(4*b*r))/(b*(1+r))
        assert min(x,1)<=a<=1
        F=1-b*r*a
        assert F<=U
        for t in [Q(j,20) for j in range(21)]+[a,U,W,min(x,1)]:
            def loss(s):
                return (abs(t-s)*(1+r*t)+(t+s)*(1-r*t))/2
            assert b*loss(a)+e*t<=F
            assert max(loss(U),b*loss(U)+e*t)<=U
            s=W if k>0 else Q(0)
            assert loss(s)+e*(1+r*t)*max(0,t-abs(t-s))/2<=W
            n+=1
        if i==5 and e==Q(1,5):
            assert (F,U,W)==(Q(27,40),Q(5,7),Q(20,27))
            gap=(r*(W-U)-Q(1,100))/2
            assert gap==Q(61,37800)
            print('scaled fixed, unknown, selective',F,U,W,'tube gap',gap)
print(n,'risk comparisons passed')
