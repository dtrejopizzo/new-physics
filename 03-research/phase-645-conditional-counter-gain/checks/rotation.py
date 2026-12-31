from fractions import Fraction as F
# Formal polynomials over Q for coefficient comparison in Wick's 2x2 minor.
def poly(i=None):
    return {(() if i is None else (i,)):F(1)}
def add(*terms):
    out={}
    for a in terms:
        for k,v in a.items():
            out[k]=out.get(k,0)+v
    return {k:v for k,v in out.items() if v}
def scale(c,a):
    return {k:c*v for k,v in a.items()}
def mul(a,b):
    return add(*({tuple(sorted(i+j)):x*y} for i,x in a.items() for j,y in b.items()))
one=poly()
# covariance entries ff, gh, fh, fg=0; response entries ff, gh=fg=0, fh
ff,gh,fh,rff,rfh,t=[poly(i) for i in range(6)]
fg=rgh=rfg={}
def det_derivative(a,b,c,d,A,B,C,D):
    return add(mul(a,D),mul(A,d),scale(-1,mul(b,C)),scale(-1,mul(B,c)))
hop=det_derivative(ff,fh,fg,gh,rff,rfh,rfg,rgh)
assert hop==mul(gh,rff)
# basis f,g,h; unnormalized rotation vector g+t*h, norm squared 1+t^2
den=add(one,mul(t,t))
block=[[one,t],[t,mul(t,t)]]
for i in range(2):
    for j in range(2):
        assert add(*(mul(block[i][k],block[k][j]) for k in range(2)))==mul(den,block[i][j])
print('Wick off-diagonal derivative and conditional projection identities exact')
