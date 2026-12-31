from fractions import Fraction as Q
assert Q(192,175)<Q(21,20)**2
assert Q(12,7)<Q(4,3)**2
assert Q(21,25)**2/2<Q(4,9)
assert Q(2,5)+Q(20,27)*Q(9,650)==Q(16,39)
assert Q(117,1000)**2<Q(9,650)<Q(118,1000)**2
n=0
for i in range(1,11):
    v=Q(i,10)
    k=(1+2*v)/12
    assert 4*k*k+4*(2*(v-k)**2+(1-k)**2)/9==Q(2,5)+Q(20,27)*(v-Q(1,10))**2
    for j in range(1,40):
        q=Q(j,40)
        for l in range(11):
            h=Q(l,10)
            w=1-h
            S=(w*(q-k)**2+h*(v*q-k)**2)/(q*(1-q))
            assert S==k*k/q+(w*(1-k)**2+h*(v-k)**2)/(1-q)-w-h*v*v
            assert h*h*(w*q*q*(1-v*v)**2/(1-q*q)-v*v/4)<=S
            n+=1
print(n,'rational stress points, curve and crossing identities OK')
