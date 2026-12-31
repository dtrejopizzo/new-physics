# Experiments
Generated arithmetic outputs. Read checks first.

## Exploratory midpoint scan
Python 3 binary64, no seed, advisory only. Run the following with python3 -I -S -B. Entries give t, w, signed contrast and both ideal intensities.

```python
from math import pi,cos,sqrt
def L(x):return pi*cos(x)/(pi*pi/4-x*x)/sqrt(2*pi)
def grid(n):return [(i+.5)*2/n-1 for i in range(n)]
def calc(t,w,n=100):
 a=b=c=d=0
 for v in grid(n):
  y=(3+v)/2
  for x in grid(n):
   h=(1-x*x)*(1-v*v)*L(x)*L(v/2)*cos(x*y*(t+w*y))*2/n**2
   a+=h;b+=h*(7*x*x-1);c+=h*v;d+=h*v*(7*x*x-1)
 r=.85;s=2.65
 k=16/15*(1+4*r*r/3)*8/15*(1+s*s/7)
 print(t,w,2*r*s*(b*c-a*d)/k,((a-r*s*d)**2+(r*b+s*c)**2)/k,((a+r*s*d)**2+(r*b-s*c)**2)/k)
for t in [-1,-.5,0,.5,1]:calc(t,1)
```

The approximate contrasts in increasing t order were 0.00472, 0.00877, 0.01069, 0.00986 and 0.00718. Use only the rational certificate for quantitative conclusions.

[Output](control.txt) from [script](../checks/control.py). No sampled data.
