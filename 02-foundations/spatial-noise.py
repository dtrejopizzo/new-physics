"""Finite matched-neighbor comparison, using GOG and GOE receipts in memory."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

root=Path(__file__).parent
s=run_path(str(root/'split.py'))
o=run_path(str(root/'onset.py'))
check=o['check']
cl,ch=o['Cmin'],o['Cmax']
check(F('.62347755664')<cl<ch<F('.62347755684'))
v=F(1,20)
r=F(1,10)
m=57
n=10*m
p=v+(1-v)/m
check(n==570 and v/p==F(3,4))
# Use the central block on the ten-path encoder and keep every other record.
long=cl+p*(s['a']-cl)
check(long>F('.62409451'))
minroot=F('.9428')
check(minroot**2<1-2*v/(1-r))
epsilon=2*v*v/((1-r*r)*(1+minroot)**2)
short=ch+(2*ch-1)*epsilon
check(short<F('.62380801'))
gaplo=F('.639754948')-ch
gaphi=F('.639762982')-cl
check(short-cl<v*gaplo/2)
check(long-ch>v*gaphi/2)
budget=s['loss']+F('.0001')
cut=F('.62395')
margin=min(cut-short,long-cut)-budget
check(margin>F('.000031') and 2*4000000000*margin**2>7)
print('nearest amplitude .05, paths',n)
print('exponential ceiling at 1e-12',int(short*10**12)+1)
print('uniform witness floor at 1e-12',int(long*10**12))
print('margin floor at 1e-12',int(margin*10**12))
print('PASS matched neighbors')
# Same two-group encoder for both channels. No postselection.
same=F(3,4)
check(0<v<same<1 and s['a']>F('.63273199'))
margin2=min(F('.628')-short,s['a']-F('.628'))-budget
check(0<2*200000*margin2**2<7)
margin2=min(F('.62827')-short,s['a']-F('.62827'))-budget
check(margin2>F('.00435') and 2*200000*margin2**2>7)
print('alternating groups: 20 paths, margin floor at 1e-12',int(margin2*10**12))
print('PASS alternating test')
