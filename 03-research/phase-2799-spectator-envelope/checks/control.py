from fractions import Fraction as F
# PV2778D replay bounds with generous moment margins.
single=F(364,1000)
double_lo=F(136,10000)
double_hi=1-F(6227,10000)-F(3634,10000)
eta=F(4,5)
trace=(single+2*double_hi)/eta
cap=F(45,100)
assert trace<2*cap and cap**2-trace*cap+double_lo/eta**2>0
# Large sign eigenvalues imply alignment with the incident plane.
mass=F(17921,10000)
s=F(85,100)
w=s*s
u=F(93,100)
# If the output occupancy were u or higher, alignment would be too small.
assert w>u*cap+(1-u)*(1-cap)
assert (w-u*cap-(1-u)*(1-cap))**2>4*u*cap*(1-u)*(1-cap)
assert F(965,1000)**2>u
factor=max(mass/2+s,mass-s*F(35,1000))
tail=F(65,10**7)
tv=F(1111,10000)*factor+2*F(142,100)*tail+tail**2
risk=1/(23800*tv+(F(22,7)/F(35,100))**2)
print('trace upper',trace,'contrast factor',factor,'risk billionths lower',int(risk*10**9))
assert risk>F(2109,10**7)
# Half-filled projection extension, coherence block eigenvalue magnitudes sqrt(1/2).
assert F(707,1000)**2<F(1,2)<F(708,1000)**2
