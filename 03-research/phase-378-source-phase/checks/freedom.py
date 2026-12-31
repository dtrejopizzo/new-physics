from fractions import Fraction as F
r=F('.35')
u=F('.01')
alpha_sin=F('.708')
assert alpha_sin**2>F(1,2)
d=alpha_sin/2+u*r
lower=1/(2*100000*u*u/(F('.25')-d*d)+1/r**2)
assert F('.01582')**2>F(1,4000) and F('.00226')**2>F(1,196000)
err=(2*F('.01582')/F('.4'))**2/16+(3*F('.0275')/4)**2
assert err<F('.0286')**2
v=(F('.0002')+F('.955')*(F('.00008')+u/4))/(49000*(F('.9')*u/2)**2)
risk=v+r*r*((F('.0286')+F('.00226'))/F('.90'))**2
print('upper',risk,'lower',lower,'ratio',risk/lower)
assert lower>F('.0057') and risk/lower<F('.49')
assert F('4.26')/F('.44')<15
assert 970/F('.44')+F('4.26')**3/(2*F('.44')**3)<5000
assert risk<F('.00283')
