import os,json,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
NM=[];JM=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;NM.append(chr(97+f)+str(r+1));j=[]
 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+a,f+b;X,Y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:j.append((x*4+(y-x%2)//2,X*4+(Y-X%2)//2 if 0<=X<8 and 0<=Y<8 else -1,a))
 JM.append(j)
TT={};KL=[["",""] for _ in range(64)];ND=0;LM=40000;OV=0;TOT=0
def gn(b,s):
 rs=[]
 def jp(i,p,pa,cv):
  for a,l,d in JM[i]:
   q=b[a]
   if l>=0 and q!="." and q.lower()!=s and b[l]=="." and (p in "BW" or d==(1 if p=="b" else -1)):
    v=295 if q in "BW" else 100
    b[i]=".";b[a]=".";b[l]=p
    cr=p=="b" and l>27 or p=="w" and l<4
    if cr:b[l]=p.upper()
    if cr:rs.append(("".join(NM[x] for x in pa+[l]),b[:],cv+v,1))
    else:
     n=len(rs);jp(l,p,pa+[l],cv+v)
     if len(rs)==n:rs.append(("".join(NM[x] for x in pa+[l]),b[:],cv+v,0))
    b[i]=p;b[a]=q;b[l]="."
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:jp(i,p,[i],0)
 if rs:return rs
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:
   for a,l,d in JM[i]:
    if b[a]=="." and (p in "BW" or d==(1 if p=="b" else -1)):
     nb=b[:];nb[i]=".";cr=p=="b" and a>27 or p=="w" and a<4
     nb[a]="B" if p=="b" and cr else "W" if p=="w" and cr else p
     rs.append((NM[i]+NM[a],nb,0,1 if cr else 0))
 return rs
def ev(b):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if p==".":continue
  n+=1;r=i//4;f=i%4*2+r%2;c=6 if 2<=f<=5 else 0
  if p=="b":v=100+7*r+c;m+=100
  elif p=="B":v=295+c;m+=295
  elif p=="w":v=-100-7*(7-r)-c;m-=100
  else:v=-295-c;m-=295
  t+=v
 return t+m*(24-n)//32
def qs(b,s,a,be,pl):
 global ND,OV
 ND+=1
 if ND>LM:OV=1;return 0
 st=ev(b)
 if s=="w":st=-st
 if st>=be:return be
 if st>a:a=st
 ms=gn(b,s)
 if not ms:return -99999+pl
 cp=[m for m in ms if m[2]]
 if not cp:return a
 cp.sort(key=lambda m:-m[2])
 o="w" if s=="b" else "b"
 for z,nb,cv,cr in cp:
  v=-qs(nb,o,-be,-a,pl+1)
  if OV:return 0
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be,pl):
 global ND,OV
 ND+=1
 if ND>LM:OV=1;return 0
 if d<=0:return qs(b,s,a,be,pl)
 k="".join(b)+s;e=TT.get(k);tb=""
 if e and e[0]>=d:
  tb=e[3]
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gn(b,s)
 if not ms:return -99999+pl
 ms.sort(key=lambda m:-(m[2]*16+(8 if m[3] else 0)+(9999 if m[0]==tb else 45 if m[0]==KL[pl][0] or m[0]==KL[pl][1] else 0)))
 o="w" if s=="b" else "b";bs=-999999;bm="";a0=a
 for z,nb,cv,cr in ms:
  v=-sr(nb,o,d-1,-be,-a,pl+1)
  if OV:return 0
  if v>bs:bs=v;bm=z
  if v>a:a=v
  if a>=be:
   if not cv and KL[pl][0]!=z:KL[pl][1]=KL[pl][0];KL[pl][0]=z
   break
 TT[k]=(d,bs,0 if bs>a0 and bs<be else 1 if bs>=be else 2,bm)
 return bs
def pk(bd,s,lg):
 global ND,OV,TOT,LM
 b=list(bd);ms=gn(b,s)
 if len(ms)<2:return ms[0][0] if ms else lg[0]
 o="w" if s=="b" else "b"
 LM=50000 if TOT<3000000 else 28000
 ND=0;OV=0;od=ms[:];bs=od[0][0];d=0;mp={m[0]:m for m in ms}
 while d<30:
  d+=1;sc=[]
  for z,nb,cv,cr in od:
   v=-sr(nb,o,d-1,-999999,999999,1)
   if OV:break
   sc.append((v,z))
  if OV or not sc:break
  sc.sort(key=lambda t:-t[0]);od=[mp[z] for v,z in sc];bs=sc[0][1]
 TOT+=ND
 if len(TT)>200000:TT.clear()
 return bs if bs in lg else lg[0]
def cl(p,d):
 for _ in range(2):
  try:
   q=u.Request(U+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
   with u.urlopen(q) as r:return json.load(r)
  except Exception:pass
 return {}
if __name__=="__main__":
 while 1:
  g=cl("/game",{})
  if g.get("status")=="done":break
  if g.get("status")!="your_move":continue
  po=g["position"].split();mv=pk(po[0],po[1],g["legal_moves"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  cl("/move",{"game":g["game"],"move":mv})
