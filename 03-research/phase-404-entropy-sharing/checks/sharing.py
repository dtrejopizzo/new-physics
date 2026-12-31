from fractions import Fraction as F
# r=s. Two orthogonal tag projectors with probabilities h and b interchanged.
h=[F(3,4),F(1,4)]
b=h[::-1]
def gap(t):
    return 1/(1+t)-sum(x*y/(x+t*y) for x,y in zip(h,b))
assert gap(F(1))==F(1,8)
# Composite monotone right-sum bound as in TAG3
n=100000
S=sum(gap(F(i,1000))*10**10//1 for i in range(1,n+1))*F(1,10**13)
lo=S-F('.001')
hi=S+F('.001')+F('1e-8')+F(1,75)
# .5 log(3) = atanh(.5)
v=sum(F(1,2)**(2*i+1)/(2*i+1) for i in range(20))
assert lo<v<v+F(1,2)**41*F(4,3)<hi
print('tilted tag penalty bracket millionths',int(lo*10**6),int(hi*10**6)+1)
# coefficient in UTS2-to-gap bound via log(1/delta)<=2/sqrt(delta)
for K in (1,2,4):
    print('K',K,'sqrt-delta coefficient',2*K+1)
