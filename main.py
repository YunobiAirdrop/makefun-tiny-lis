import os,bisect as b
n,=os.listdir('/input')
d=map(int,open('/input/'+n).read().split())
f=open('/output/'+n[:-2]+'out','w')
for _ in range(next(d)):
 m=next(d);a=[]
 for _ in range(m):x=next(d);a[(i:=b.bisect_left(a,x)):i+1]=x,
 print(len(a),file=f)