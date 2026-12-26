"""Finite one-mode test. Integer outward roots, rational error bounds and
a separate complex arithmetic check of the three actual detector rows.
No input files. The floating check is diagnostic only.
"""
from fractions import Fraction as F
from math import factorial, isqrt, sqrt
from cmath import exp, pi


def need(ok):
    if not ok:
        raise ArithmeticError("bound failed")


def roots(x):
    a = isqrt(int(F(x)*10**40))
    return F(a,10**20), F(a+1,10**20)


def bound(name, a, b):
    def fmt(k):
        return str(k//10**10)+"."+str(k%10**10).zfill(10)
    need(0 <= a <= b)
    print(name, "["+fmt(a*10**10//1)+", "+fmt(-(-b*10**10//1))+"]")


def main():
    eta=F(4,5)
    lo,hi=roots(2)
    bound("product before loss in hbar",3-2*hi,3-2*lo)
    bound("product after loss in hbar",(3-2*hi)/eta,(3-2*lo)/eta)
    bound("single-mode Gaussian floor in hbar",1/eta,1/eta)
    gain=1+lo/2
    R=lambda x:roots(x)[1]
    # Third derivative bounds on any unit projection of the two-vector
    # of reported means. Gaussian generator variance is at most 3.
    c1=(2*R(F(105,8))+6*R(F(15,4)*F(3,2)))/6
    cg=(2*R(15)+6*R(3))*3*R(3)/6
    step=F(1,10)
    low=eta*(gain-hi*c1*step**2)
    up=eta*(hi/2+hi*cg*step**2)
    bias,random=F(3,1000),F(8,1000)
    err=2*(bias+random)/step
    bound("difference constants upper",c1,cg)
    bound("finite non-Gaussian lower",low,low)
    bound("finite Gaussian upper",up,up)
    bound("gap after allowances",up+err,low-err)
    need(low-err>F(103,100)>up+err)
    n=240000
    x=n*random*random/2
    prob=16/sum(x**k/factorial(k) for k in range(50))
    bound("error upper",0,prob)
    need(prob<F(75,10000))
    print("incident count",4*n)
    # Components in order 0,1,2. Complex analyzer rows, real scores.
    A=[[-exp(2j*pi*j/3)/sqrt(3),1/sqrt(3),exp(-2j*pi*j/3)/sqrt(3)] for j in range(3)]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    for i,row in enumerate(A):
        for j,other in enumerate(A):
            need(abs(dot(row,[z.conjugate() for z in other])-int(i==j))<2e-15)
    vectors=[[-1/sqrt(2),0,1],[1j/sqrt(2),0,1j]]
    scores=[[2*(dot(row,v)/row[1]).real for v in vectors] for row in A]
    for i in range(2):
        for j in range(2):
            need(abs(sum(w[i]*w[j] for w in scores)/3-(3+2*sqrt(2))*(i==j))<5e-15)
    print("orthogonality and score diagnostic PASS")
    print("PASS")


if __name__=="__main__":
    main()
