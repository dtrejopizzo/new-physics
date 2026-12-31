from fractions import Fraction as Q

def interval(x):
    lower=sum(x**n/(n*(n-1)) for n in range(2,41,2))
    return lower,lower+x**42/(42*41*(1-x*x))

for u,sign in [(Q(1,2),1),(Q(4,5),-1)]:
    a,b=interval(u/2)
    c,d=interval(u)
    lo,hi=21*a-5*d,21*b-5*c
    assert sign*lo>0 and sign*hi>0
    print(u, "26 times entropy difference in micro-nats between",
          lo*10**6//1, "and", hi*10**6//1+1)
