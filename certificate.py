from fractions import Fraction as F
from itertools import product
for r in range(4):
 z=4 if r==0 else r
 fx=F(23*3**z,20)%1;fy=F(27*3**z,20)%1;a=int(F(23*3**z,20))%3;b=int(F(27*3**z,20))%3
 for phase in ['pre','at','post']:
  if phase=='at' and r!=3:continue
  aa=a-(phase=='at');ts=[0,F(1,3**((3-r)%4 or 4))] if phase=='pre' else [0];
  for p,q in product(range(2),repeat=2):
   if (p,q)==(aa,b):continue
   v=[(fx-t-p+aa-A*(fy-q+b)+A/2,fx-t-p+aa-A*(fy-q+b)-F(1,2)) for A,t in product([(F(23*3**7-20,27*3**7) if phase=="pre" and r==3 else F(601,729)),F(23,27)],ts)]
   gap=max(-max(x[0] for x in v),min(x[1] for x in v));assert gap>0,(r,phase,p,q,gap)
