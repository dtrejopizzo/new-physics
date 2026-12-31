from fractions import Fraction as Q
for i in range(1,101):
    u=Q(i,101)
    for k in range(101):
        g=Q(k,100)
        v2=u*u*g
        assert (1-g)*v2 <= g*(1-v2)
        assert (g*u*u/2)**2 >= Q(25,144)*u**4*g**3
print("10100 rational erasure controls passed")
