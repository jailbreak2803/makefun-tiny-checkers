import json,os,sys,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.loads(U.urlopen(q).read())
F="abcdefgh"
def nm(s):return F[(s&3)*2+(s>>2&1)]+str((s>>2)+1)
D=[]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1);d=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+dr,f+df
  d.append(r2*4+f2//2 if 0<=r2<8 and 0<=f2<8 else -1)
 D.append(d)
MP=(7,5,5,7,3,6,6,2,4,8,8,3,6,12,12,5,8,14,14,6,12,18,18,10,20,26,26,18,0,0,0,0)
KP=(0,2,2,0,2,6,6,2,2,8,8,2,2,8,8,2,2,8,8,2,2,6,6,2,2,6,6,2,0,2,2,0)
BM=tuple(100+x for x in MP);BK=tuple(290+x for x in KP)
WM=tuple(-(100+MP[31-i]) for i in range(32));WK=tuple(-(290+KP[31-i]) for i in range(32))
PV={"b":BM,"B":BK,"w":WM,"W":WK}
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p!=".":s+=PV[p][i]
 return s
def jc(b,s,t,path,cp,out):
 p=b[s];K=p.isupper()
 for d in range(4) if K else (0,1) if t>0 else (2,3):
  m=D[s][d]
  if m<0:continue
  q=b[m]
  if q=="." or (q in "bB")==(t>0):continue
  l=D[m][d]
  if l<0 or b[l]!=".":continue
  b[s]=".";b[m]="."
  np=p;cr=False
  if not K and (l>>2)==(7 if t>0 else 0):np="B" if t>0 else "W";cr=True
  b[l]=np;path.append(l);cp.append(m)
  if cr:out.append((tuple(path),tuple(cp)))
  else:
   n=len(out);jc(b,l,t,path,cp,out)
   if len(out)==n:out.append((tuple(path),tuple(cp)))
  path.pop();cp.pop();b[s]=p;b[m]=q;b[l]="."
def gen(b,t):
 out=[]
 for s in range(32):
  p=b[s]
  if p!="." and (p in "bB")==(t>0):jc(b,s,t,[s],[],out)
 if out:return out
 for s in range(32):
  p=b[s]
  if p=="." or (p in "bB")!=(t>0):continue
  for d in range(4) if p.isupper() else (0,1) if t>0 else (2,3):
   u=D[s][d]
   if u>=0 and b[u]==".":out.append(((s,u),()))
 return out
def do(b,m):
 path,cp=m;p=b[path[0]];b[path[0]]="."
 tk=[b[c] for c in cp]
 for c in cp:b[c]="."
 q=p
 if p=="b" and path[-1]>=28:q="B"
 elif p=="w" and path[-1]<4:q="W"
 b[path[-1]]=q
 return p,tk
def un(b,m,st):
 path,cp=m;p,tk=st
 b[path[-1]]=".";b[path[0]]=p
 for c,q in zip(cp,tk):b[c]=q
class TO(Exception):pass
TT={};KL={};ND=0;CAP=16000;SP=0
INF=10**9;MATE=100000
def sr(b,t,dep,a,be,ply,nc):
 global ND;ND+=1
 if ND&1023==0 and ND>CAP:raise TO
 if nc>=40:return 0
 key=("".join(b),t);e=TT.get(key);tm=None
 if e:
  tm=e[3]
  if e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
 mv=gen(b,t)
 if not mv:return -MATE+ply
 if dep<=0 and not mv[0][1]:return ev(b) if t>0 else -ev(b)
 a0=a
 def sc(m):
  if m==tm:return 1<<30
  if m[1]:return (1<<20)+sum(290 if b[c].isupper() else 100 for c in m[1])
  if m in KL.get(ply,()):return 1<<15
  return 0
 mv.sort(key=sc,reverse=True)
 best=-INF;bm=None
 for m in mv:
  st=do(b,m)
  v=-sr(b,-t,dep-1,-be,-a,ply+1,0 if m[1] else nc+1)
  un(b,m,st)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    k=KL.setdefault(ply,[])
    if m not in k:k.insert(0,m);del k[2:]
   break
 TT[key]=(dep,best,0 if a0<best<be else 1 if best>=be else 2,bm)
 return best
def mstr(m):return "".join(nm(s) for s in m[0])
def choose(pos,legal):
 global ND,CAP,SP
 f=pos.split();b=list(f[0]);t=1 if f[1]=="b" else -1;nc=int(f[2])
 mv=gen(b,t)
 if len(mv)==1:return mstr(mv[0])
 if len(TT)>300000:TT.clear()
 ND=0;CAP=44000 if SP<2500000 else 12000
 best=mv[0];dep=1
 try:
  while dep<40:
   a=-INF;bb=best
   for m in sorted(mv,key=lambda m:m!=best):
    st=do(b,m)
    v=-sr(b,-t,dep-1,-INF,-a,1,0 if m[1] else nc+1)
    un(b,m,st)
    if v>a:a=v;bb=m
   best=bb;dep+=1
 except TO:pass
 SP+=ND
 s=mstr(best)
 if s in legal:return s
 def r(m):
  ps=[m[i:i+2] for i in range(0,len(m),2)]
  return -(len(ps)-1) if abs(int(ps[1][1])-int(ps[0][1]))==2 else 0
 return min(legal,key=r)
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
