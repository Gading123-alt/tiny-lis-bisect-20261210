from bisect import*;from glob import*
i=glob('/input/*')[0]
a=map(int,open(i).read().split())
o=open(f'/output/{i[7:-3]}.out','w')
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  j=bisect_left(t,x:=next(a));t[j:j+1]=x,
 print(len(t),file=o)
