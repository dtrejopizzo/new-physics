"""Exact finite controls for EC1828AC, independent of convergence proof."""
from fractions import Fraction as F
from math import prod

def q(x,t):
    return 2*x*(1+t)/((1+x)*(x+t))

cases=0
for b in (F(1,100),F(1,3),F(9,10)):
    for n in (1,2,5,12):
        nodes=[b+(1-b)*j/(n+1) for j in range(1,n+1)]
        residues=[c*prod(x/(x-c) for x in nodes if x!=c) for c in nodes]
        for t in (b/n,F(1,10),F(1),F(19)):
            f=sum(a/(c+t) for a,c in zip(residues,nodes))
            assert f==prod(c/(c+t) for c in nodes)
            w=-f/(b+t)
            u=1/t
            reverse=-u*sum(a/(1+u*c) for a,c in zip(residues,nodes))/(1+b*u)
            assert reverse==t*w
            assert (1+b*u)/(1+u)*reverse**2/t**2==(b+t)/(1+t)*w**2
            assert q(b,t)==q(1/b,u)<2/(1+b)
            cases+=1
print(cases,"rational filter, adjoint Jacobian and multiplier checks passed")
