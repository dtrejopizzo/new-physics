from fractions import Fraction as F
a=s=F(1)
for j in range(1,15):
    a/=j
    s+=a
assert 400000/s**40<F(171,10**14)
assert 8*100000*F(10*100000,8)*F(1,10**14)<=F(1,1000)
print("Strict disk risk overhead < 171/10^14; extra grid overhead < 1/1000 using pi^2 < 10")
