import bisect,glob
i=glob.glob('/input/*')[0]
o=''
for s in open(i).readlines()[2::2]:
 t=[]
 for x in map(int,s.split()):
  t[(j:=bisect.bisect_left(t,x)):j+1]=[x]
 o+=f'{len(t)}\n'
open(i.replace('in','out'),'w').write(o)
