from fractions import Fraction as F
from itertools import combinations
# Gaussian integers for amplitudes. Aperture annihilators multiplied by five.
def act(state,j,dag):
    out={}
    for bits,a in state.items():
        for m,c in [(j,4),(4+j,3)]:
            if bool(bits>>m&1)==dag:continue
            y=bits^(1<<m)
            out[y]=out.get(y,0)+a*c*(-1)**bin(bits% (1<<m)).count('1')
    return out
def num(s,j):return act(act(s,j,False),j,True)
def gate(s):
    out=s.copy()
    for j in (1,2):
        for k,v in num(num(s,j),0).items():
            out[k]=out.get(k,0)-50*v
    # normalize identity and n_i n_j terms to common scale
    for k,v in s.items():out[k]+=15624*v
    for k,v in num(num(num(s,1),2),0).items():
        out[k]=out.get(k,0)+4*v
    return out
def inner(s,t):return sum(a.conjugate()*t.get(k,0) for k,a in s.items())
for ph in (1,1j,-1j):
    for slope in (1,1j):
        states={}
        for i,j in combinations(range(4),2):
            b=(1<<i)+(1<<j)
            states[b]=gate({b+32:1,b+64:ph})
        for i,j in combinations([0,3,1],2):
            val=0
            for b,s in states.items():
                sign=(-1)**sum(k for k in range(4) if b>>k&1)
                weight=sign*(slope.conjugate() if b&1 else slope)
                val+=weight*inner(s,act(act(states[15-b],j,False),i,True))
            assert val==int(val.real)+1j*int(val.imag)
            coef=1j*ph.imag*slope.conjugate() if (i,j)==(0,3) else 0j
            amp=F(4*16**2*9,6*25**3)
            den=6*2*25*15625**2
            assert F(int(val.real),den)==amp*int(coef.real)
            assert F(int(val.imag),den)==amp*int(coef.imag)
print('18 eight-mode CAR checks; coherent slope',amp)
