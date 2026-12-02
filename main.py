import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)];F=[(i&3)*2+(R[i]&1)for i in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
ST=[tuple(-1 if not(0<=R[s]+dr<8 and 0<=F[s]+df<8)else(R[s]+dr)*4+(F[s]+df)//2 for dr,df in D)for s in range(32)]
PM=[0]*32;PK=[0]*32;AD=(0,0,2,4,7,11,16,0)
for s in range(32):
 r=R[s];f=F[s];PM[s]=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7)else 0)+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0);PK[s]=3*(min(f,7-f)+min(r,7-r))-6
def ds(s,k):return(0,1,2,3)if k else((0,1)if s==0 else(2,3))
def jumps(q,k,B,W,K,s,p,c,o):
 th=W if s==0 else B;any=False;oc=B|W
 for d in ds(s,k):
  m=ST[q][d]
  if m<0 or not(th>>m)&1:continue
  l=ST[m][d]
  if l<0 or(oc>>l)&1:continue
  any=True
  B2,W2=(B,W^(1<<m))if s==0 else(B^(1<<m),W)
  K2=K^(1<<m) if(K>>m)&1 else K
  p.append(l);c2=c|(1<<m)
  if not k and(l>=28 if s==0 else l<4):o.append((tuple(p),c2,1))
  else:jumps(l,k,B2,W2,K2,s,p,c2,o)
  p.pop()
 if not any and c:o.append((tuple(p),c,0))
def gen(B,W,K,s):
 us=B if s==0 else W;o=[];m=us;oc=B|W
 while m:
  lb=m&-m;q=lb.bit_length()-1;m^=lb
  jumps(q,(K>>q)&1,B,W,K,s,[q],0,o)
 if o:return o
 m=us
 while m:
  lb=m&-m;q=lb.bit_length()-1;m^=lb;k=(K>>q)&1
  for d in ds(s,k):
   t=ST[q][d]
   if t>=0 and not(oc>>t)&1:o.append(((q,t),0,1 if not k and(t>=28 if s==0 else t<4)else 0))
 return o
def sm(m,P):
 v=0
 while m:lb=m&-m;v+=P[lb.bit_length()-1];m^=lb
 return v
def ev(B,W,K,s):
 bm=B&~K;wm=W&~K;bk=B&K;wk=W&K
 mt=100*(bm.bit_count()-wm.bit_count())+175*(bk.bit_count()-wk.bit_count())
 po=sm(bm,PM)-sm(wm,PM[::-1])+sm(bk,PK)-sm(wk,PK[::-1])
 sc=mt+po+mt*(24-(B|W).bit_count())//96
 return sc if s==0 else -sc
def do(B,W,K,s,mv):
 p,cp,cr=mv;a=p[0];b=p[-1]
 if s==0:B2=(B^(1<<a))|(1<<b);W2=W&~cp
 else:W2=(W^(1<<a))|(1<<b);B2=B&~cp
 K2=K&~(1<<a)&~cp
 if((K>>a)&1)or cr:K2|=1<<b
 return B2,W2,K2,1-s
TT={};ND=[0];LM=10000;AB=[False]
def neg(B,W,K,s,q,cap,dep,al,be,ply):
 ND[0]+=1
 if ND[0]>=LM:AB[0]=True;return 0
 if q>=40:return 0
 mv=gen(B,W,K,s)
 if not mv:return -100000+ply
 if ply>=cap:return 0
 cm=mv[0][1]!=0
 if dep<=0 and not cm:return ev(B,W,K,s)
 key=B|(W<<32)|(K<<64)|(s<<96)|(q<<97)
 e=TT.get(key)
 if e and e[0]>=dep:
  sc=e[1];sc+=ply*(sc<-90000)-ply*(sc>90000)
  if e[2]==1:return sc
  if e[2]==2 and sc>=be:return sc
  if e[2]==3 and sc<=al:return sc
 t=e[3] if e else 0
 mv.sort(key=lambda m:(m==t,100*m[1].bit_count()+75*(m[1]&K).bit_count()),reverse=True)
 best=-100001;al0=al;bmv=mv[0]
 for m in mv:
  B2,W2,K2,ns=do(B,W,K,s,m)
  sc=-neg(B2,W2,K2,ns,0 if m[1] else q+1,cap,dep-1 if dep>0 else 0,-be,-al,ply+1)
  if AB[0]:return 0
  if sc>best:best=sc;bmv=m
  if sc>al:al=sc
  if al>=be:break
 fl=3 if best<=al0 else 2 if best>=be else 1
 TT[key]=(dep,best-ply*(best<-90000)+ply*(best>90000),fl,bmv)
 return best
def parse(pos):
 t,sq,q=pos.split()
 B=sum(1<<i for i,ch in enumerate(t) if ch in'bB')
 W=sum(1<<i for i,ch in enumerate(t) if ch in'wW')
 K=sum(1<<i for i,ch in enumerate(t) if ch in'BW')
 return B,W,K,0 if sq=='b' else 1,int(q)
def root(B,W,K,s,q,cap):
 mv=gen(B,W,K,s);order=list(mv);bmv=mv[0];bsc=0
 for d in range(1,13):
  ND[0]=0;AB[0]=False;scs=[]
  for m in order:
   B2,W2,K2,ns=do(B,W,K,s,m)
   sc=-neg(B2,W2,K2,ns,0 if m[1] else q+1,cap,d-1,-100001,100001,1)
   if AB[0]:break
   scs.append((sc,m))
  else:
   scs.sort(key=lambda x:x[0],reverse=True);order=[m for _,m in scs];bsc,bmv=scs[0]
   if bsc>90000:break
   continue
  break
 return bmv
def post(p,b):
 with urllib.request.urlopen(U+p,json.dumps(b).encode()) as x:return json.load(x)
def txt(mv):return "".join(chr(97+F[x])+str(R[x]+1) for x in mv[0])
def choose(g):
 B,W,K,s,q=parse(g["position"]);legal=g["legal_moves"]
 if len(legal)==1:return legal[0]
 t=txt(root(B,W,K,s,q,400-g["plies"]))
 return t if t in legal else legal[0]
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g)})
  print(g['game'],g['outcome'],g['reason'])
 print(g['wins'],g['draws'],g['losses'])
