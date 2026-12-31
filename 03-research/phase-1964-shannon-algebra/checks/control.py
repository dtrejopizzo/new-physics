from fractions import Fraction as Q
from itertools import permutations
t=Q(1,4)
h=Q(1,8)
f=2*(t**3+h*t*t)/(1-t*t)
lip=2*(3*t*t+2*h*t)/(1-t*t)+2*t*f/(1-t*t)
assert h+f<t and lip<1
print("radius image",h+f,"Lipschitz",lip)
b=Q(3,5)
assert (1+b)/(1-b)==4 and 16*Q(1,64)*2==Q(1,2)
for n in range(2,9):
    hits=0
    for s in permutations(range(n)):
        if all(s[i]==i and s[i+1]==i+1 for i in range(n-1)):
            hits+=1
    assert hits==1
print("one surviving matrix-unit path at orders 2 through 8")
