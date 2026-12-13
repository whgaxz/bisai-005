from glob import*
a=open(f:=glob('/input/*')[0]).read().split()
o=''
for _ in[0]*int(a.pop(0)):
 R=int(a.pop(0));W=int(a.pop(0))+1
 g='#'*W+'#'.join(a.pop(0)for _ in[0]*R)+'#'*W
 d=[c=='#'for c in g];d[s:=g.find('S')]=1;q=[s]
 for p in q:
  for n in p-1,p+1,p-W,p+W:
   if not d[n]:d[n]=d[p]+1;q+=n,
 o+=f'{d[g.find("E")]-1}\n'
open(f'/output/{f[7:-3]}.out','w').write(o)
