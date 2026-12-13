import glob
f,=glob.glob('/input/*')
a=open(f).read().split();i=1
while a[i:]:
 R=int(a[i]);W=int(a[i+1])+1;i+=2
 g='#'*-~W+'#'.join(a[i:i+R])+'#'*-~W;i+=R;q=v={g.index('S')};e=g.index('E');d=0
 while q:
  if e in q:break
  d+=1;q={p+x for p in q for x in(1,-1,W,-W)if g[p+x]!='#'}-v;v|=q
 else:d=-1
 print(d,file=open(f'/output/{f[7:-2]}out','a'))
