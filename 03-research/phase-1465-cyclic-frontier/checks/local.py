from fractions import Fraction as Q
from math import factorial
def info(k):
    ev=sorted([Q(5,4*k)]*(k-1)+[Q(5-k,4*k)]+[Q(0)]*(5-k))[1:]
    assert len(ev)==4 and sum(ev)==1
    return sum(Q(1,4)/(1+2*x) for x in ev[:2])
for k in range(1,6):
    print(k,info(k),'relative gain',Q(1,2)/info(k))
assert [info(k) for k in range(1,6)]==[Q(1,2),Q(1,2),Q(7,16),Q(44,117),Q(1,3)]
eta=Q(4,5)
u=Q(1,10)
c=5*u*u/9
def risk(F):
    B=u*u*F/(16*(u-c*Q(21,16)))+Q(11,10)*u*6/22000
    x=88000*(Q(16,1000)*u-B)
    assert x>0
    return 4/sum(x**j/factorial(j) for j in range(55))
for k in range(1,5):
    p=Q(1,20)
    ceiling=risk(eta**2*((1-p)*info(5)+p*info(k)))
    assert ceiling<Q(1,1000)
    print('5 percent subset messages',k,'tail upper ppm',-(-ceiling*10**6//1))
for k in range(1,6):
    # Four nonzero characters sum to -1 off the diagonal.
    for diff in range(1,5):
        assert sorted((diff*j)%5 for j in range(1,5))==[1,2,3,4]
    gram=[[Q(1 if i==j else -Q(1,4),k) for i in range(k)] for j in range(k)]
    assert all(sum(row)==Q(5-k,4*k) for row in gram)
    for row in gram:
        i=gram.index(row)
        for j in range(1,k):
            assert row[j]-row[0]==Q(5,4*k)*((i==j)-(i==0))
