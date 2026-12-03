import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 for i in range(4):
  try:
   q=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
   return json.loads(U.urlopen(q).read())
  except Exception:
   if i==3:raise
NB=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1);row=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+dr,f+df
  row.append(r2*4+f2//2 if 0<=r2<8 and 0<=f2<8 else -1)
 NB.append(tuple(row))
def sq(i):return "abcdefgh"[(i&3)*2+(i>>2&1)]+str((i>>2)+1)
def cp(b,i,t,path,gone,res):
 p=b[i];K=p.isupper()
 for d in range(4) if K else (0,1) if t>0 else (2,3):
  m=NB[i][d]
  if m<0:continue
  q=b[m]
  if q=="." or (q in "bB")==(t>0):continue
  l=NB[m][d]
  if l<0 or b[l]!=".":continue
  b[i]=".";b[m]="."
  cr=not K and (l>=28 if t>0 else l<4)
  b[l]=p.upper() if cr else p
  path.append(l);gone.append(m)
  if cr:res.append((tuple(path),tuple(gone)))
  else:
   n=len(res);cp(b,l,t,path,gone,res)
   if len(res)==n:res.append((tuple(path),tuple(gone)))
  path.pop();gone.pop();b[i]=p;b[m]=q;b[l]="."
def gen(b,t):
 res=[]
 for i in range(32):
  p=b[i]
  if p!="." and (p in "bB")==(t>0):cp(b,i,t,[i],[],res)
 if res:return res
 for i in range(32):
  p=b[i]
  if p=="." or (p in "bB")!=(t>0):continue
  for d in range(4) if p.isupper() else (0,1) if t>0 else (2,3):
   u=NB[i][d]
   if u>=0 and b[u]==".":res.append(((i,u),()))
 return res
def do(b,m):
 path,gone=m;p=b[path[0]];b[path[0]]="."
 tk=tuple(b[c] for c in gone)
 for c in gone:b[c]="."
 q=p
 if p=="b" and path[-1]>=28:q="B"
 elif p=="w" and path[-1]<4:q="W"
 b[path[-1]]=q
 return p,tk
def un(b,m,st):
 path,gone=m;p,tk=st
 b[path[-1]]=".";b[path[0]]=p
 for c,q in zip(gone,tk):b[c]=q
MP=(6,4,4,6,4,7,7,4,5,9,9,5,8,13,13,7,10,16,16,9,14,21,21,12,22,29,29,20,0,0,0,0)
KP=(0,2,2,0,2,5,5,2,2,6,6,2,2,6,6,2,2,6,6,2,2,6,6,2,2,5,5,2,0,2,2,0)
BM=tuple(100+x for x in MP);BK=tuple(300+x for x in KP)
WM=tuple(-(100+MP[31-i]) for i in range(32));WK=tuple(-(300+KP[31-i]) for i in range(32))
PV={"b":BM,"B":BK,"w":WM,"W":WK}
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p!=".":s+=PV[p][i]
 return s
class TO(Exception):pass
TT={};KL={};ND=0;CAP=36000;SP=0
INF=10**9;MATE=99999
def neg(b,t,dep,a,be,ply,nc):
 global ND;ND+=1
 if ND&1023==0 and ND>CAP:raise TO
 if nc>=40:return 0
 mv=gen(b,t)
 if not mv:return -MATE+ply
 if dep<=0 and not mv[0][1]:return ev(b)*t
 key=("".join(b),t);e=TT.get(key);tm=None
 if e:
  tm=e[3]
  if e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
 def sc(m):
  if m==tm:return 1<<28
  if m[1]:return (1<<18)+sum(300 if b[c].isupper() else 100 for c in m[1])+8*len(m[1])
  if m in KL.get(ply,()):return 1<<14
  p=b[m[0][0]]
  if p in "bw" and (m[0][-1]>=28 if p=="b" else m[0][-1]<4):return 1<<10
  return 0
 mv.sort(key=sc,reverse=True)
 best=-INF;bm=None;a0=a
 for m in mv:
  st=do(b,m);v=-neg(b,-t,dep-1,-be,-a,ply+1,0 if m[1] else nc+1);un(b,m,st)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    k=KL.setdefault(ply,[])
    if m not in k:k.insert(0,m);del k[2:]
   break
 TT[key]=(dep,best,0 if a0<best<be else 1 if best>=be else 2,bm)
 return best
def ms(m):return "".join(sq(s) for s in m[0])
def ch(pos,legal):
 global ND,CAP,SP
 f=pos.split();b=list(f[0]);t=1 if f[1]=="b" else -1;nc=int(f[2])
 mv=gen(b,t)
 if len(mv)==1:return ms(mv[0])
 if len(TT)>250000:TT.clear()
 ND=0;CAP=36000 if SP<2200000 else 20000 if SP<3400000 else 12000
 best=mv[0];dep=1
 try:
  while dep<40:
   a=-INF;bb=best
   for m in sorted(mv,key=lambda x:x!=best):
    st=do(b,m);v=-neg(b,-t,dep-1,-INF,-a,1,0 if m[1] else nc+1);un(b,m,st)
    if v>a:a=v;bb=m
   best=bb;dep+=1
 except TO:pass
 SP+=ND;s=ms(best)
 if s in legal:return s
 for x in legal:
  if x[:2]==s[:2] and x[-2:]==s[-2:]:return x
 return legal[0]
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
