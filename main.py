import os
from bisect import*
a=os.listdir('/input')[0]
b=[*map(int,open('/input/'+a).read().split())]
p=1
r=[]
for _ in range(b[0]):
 n=b[p];p+=1;d=[]
 for x in b[p:p+n]:
  j=bisect_left(d,x)
  if j<len(d):d[j]=x
  else:d.append(x)
 p+=n;r+=str(len(d)),
open('/output/'+a[:-2]+'out','w').write('\n'.join(r))
