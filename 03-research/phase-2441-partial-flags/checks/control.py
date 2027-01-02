from fractions import Fraction as F
for i in range(1,101):
    z=F(i,10)
    for j in range(101):
        x=F(j,100)
        assert 1/(1+z-z*x)<=(1-x)/(1+z)+x
    a,b=1+z,1+2*z
    H=(1/a+1/b)/2
    assert (a/(a*H)**2+b/(b*H)**2)/2==1/H
e=F(1,1024)
assert 1/(1+4*e*(1-e))>1-10*e/2
assert F(2,7)*F(3,2)-F(1,2)==-F(1,14)
print("10100 chords, 100 weights, counterexample and threshold passed")
