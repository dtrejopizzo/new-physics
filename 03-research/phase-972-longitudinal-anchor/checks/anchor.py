from fractions import Fraction as Q
# x <= 1/4. Loss <= 1 - 1/sqrt(2) < 3/10.
assert Q(7,10)**2 < Q(1,2)
assert Q(3,10) <= (Q(2,4)-Q(1,16))*Q(3,4)
# x >= 1/4. Loss <= 3(1-x)/4.
assert Q(3,4)+Q(1,16) <= (2+8*Q(1,4))/4
assert Q(3,8)**2 > 2*Q(1,4)**2
# At c/s=3 the penalty is (1-x)(2+8x).
assert 3**2-1-2*3==2 and 3**2-1==8
# Interior check: a rational Bell mixture on the narrow trine.
c,s=Q(24,25),Q(7,25)
p,q=Q(4,5),Q(1,5)
t2=c*c+s*s*(p-q)**2
assert (t2-c*c)/(s*s)==Q(9,25)
assert (p**3+q**3+2*Q(2,5)**3)==Q(81,125)
print("two sector bounds and slope passed")
print("trine squared bias",t2,"squared recovery floor",Q(81,125))
