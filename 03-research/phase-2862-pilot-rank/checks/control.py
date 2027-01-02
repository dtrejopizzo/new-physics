from fractions import Fraction as F
from math import factorial
Q,P,b,L=map(F,['.060214','.060690','.035025','.8'])
gap=F('.000252')
# |signed mean| <= P sharpens mass penalty
det=(Q*2*L*b-gap*P)/2
assert det>0
assert det**2>F('.079')**2*P**2*2*P
r=F('.013')
assert 2*F('.8')*(F('1.000001')*r)**2<F('.017')**2
threshold=F('.048')
margin=min(F('.079')-threshold,threshold-F('.017'))
x=22500*(margin/2)**2
partial=sum(x**k/factorial(k) for k in range(26))
tv=1-16/partial
assert tv>F('.927')
assert 16*F('.00325')**2==r**2
print('det lower trillionths',int(det*10**12),'margin',margin,'TV lower millionths',int(tv*10**6))
