o=open
from os import*
e=getenv;i=e('MAKEFUN_INPUT_DIR','/input');n='/'+listdir(i)[0]
s=iter(o(i+n).read().split()).__next__
f=o(e('MAKEFUN_OUTPUT_DIR','/output')+n[:-2]+'out','w')
for _ in[0]*int(s()):
 R=int(s());w=int(s())+1;g='#'+'#'.join(s()for _ in[0]*R)+'#'*w;v=t={g.index('S')};u=g.index('E');d=0
 while t and u not in t:d+=1;t={p+x for p in t for x in(1,-1,w,-w)if g[p+x]!='#'}-v;v|=t
 print(d*(u in t)or-1,file=f)