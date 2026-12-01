import json,os,urllib.request as U
M=0xffffffff;E=0x0f0f0f0f;O=0xf0f0f0f0;L=0x77777777;R=0xeeeeeeee;C=[0xf0000000,15]
INF=1<<20;LIM=6000;TT={};N=0;A=0;H={}
def S(p,d):
 if d==0:return((p&E)<<4|(p&O&L)<<5)&M
 if d==1:return((p&E&R)<<3|(p&O)<<4)&M
 if d==2:return(p&O&L)>>3|(p&E)>>4
 return(p&O)>>4|(p&E&R)>>5
def name(i):return chr(97+(i%4*2+(i//4)%2))+str(i//4+1)
def text(m):return''.join(name(i) for i in m[0])
def gen(b,w,k,s):
 us=(b,w)[s];th=(w,b)[s];oc=us|th;dm=(0,1) if s==0 else (2,3);mn=us&~k;kg=us&k;cp=0
 for d in dm:
  md=S(mn,d)&th;cp|=S(md,d)&~oc
 for d in (0,1,2,3):
  md=S(kg,d)&th;cp|=S(md,d)&~oc
 out=[]
 if cp:
  def rec(p,path,taken,occ,thm,king):
   bit=1<<p;ext=0
   for d in ((0,1,2,3) if king else dm):
    mid=S(bit,d)&thm
    if not mid:continue
    land=S(mid,d)&~occ
    if not land:continue
    ext=1;j=land.bit_length()-1
    if not king and C[s]>>j&1:out.append((path+(j,),taken|mid))
    else:rec(j,path+(j,),taken|mid,occ&~mid&~bit,thm&~mid,king)
   if not ext and taken:out.append((path,taken))
  p=us
  while p:
   i=(p&-p).bit_length()-1;p&=p-1;bit=1<<i
   if not any(S(bit,d)&th and S(S(bit,d)&th,d)&~oc for d in ((0,1,2,3) if k&bit else dm)):continue
   rec(i,(i,),0,oc&~bit,th,bool(k&bit))
  return out
 p=us
 while p:
  i=(p&-p).bit_length()-1;p&=p-1;bit=1<<i
  for d in ((0,1,2,3) if k&bit else dm):
   to=S(bit,d)&~oc
   if to:out.append(((i,to.bit_length()-1),0))
 return out
def play(b,w,k,s,m,q):
 path,taken=m;f=1<<path[0];t=1<<path[-1];kg=k&f
 if s:nb=b&~taken;nw=w&~f|t
 else:nb=b&~f|t;nw=w&~taken
 k=k&~taken&~f
 if kg or C[s]&t:k|=t
 return nb,nw,k,1-s,0 if taken else q+1
def ev(b,w,k,s):
 sc=0
 for p in range(32):
  z=1<<p;r=p//4
  if b&z:sc+=300 if k&z else 100+r*5
  if w&z:sc-=300 if k&z else 100+(7-r)*5
 for p in range(32):
  if k&(1<<p):
   f=p%4*2+(p//4)%2;r=p//4;c=min(f,7-f)+min(r,7-r)-3
   sc+=6*c if b&(1<<p) else -6*c
 return sc if s==0 else -sc
def ab(b,w,k,s,d,a,be,q,pl):
 global N,A
 N+=1
 if q>=40:return 0
 if N>LIM:A=1;return 0
 ms=gen(b,w,k,s)
 if not ms:return -INF+pl
 if pl>=400:return 0
 if d<=0 and not ms[0][1]:return ev(b,w,k,s)
 key=(b,w,k,s);e=TT.get(key);tt=e[3] if e else None
 if e and e[0]>=d:
  v=e[2]-pl if e[2]>INF-1000 else e[2]+pl if e[2]<-INF+1000 else e[2]
  if e[1]==0 or e[1]==2 and v>=be or e[1]==3 and v<=a:return v
 ms.sort(key=lambda m:(m!=tt,-m[1].bit_count(),m[0]!=H.get((s,m[0]))))
 a0=a;best=-INF-1;bm=ms[0]
 for m in ms:
  nb,nw,nk,ns,nq=play(b,w,k,s,m,q)
  v=-ab(nb,nw,nk,ns,d-1,-be,-a,nq,pl+1)
  if A:break
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:H[(s,m[0])]=m[0]
   break
 if A:return 0
 z=best+(pl if best>INF-1000 else -pl if best<-INF+1000 else 0)
 TT[key]=(d,0 if a0<best<be else 2 if best>=be else 3,z,bm)
 return best
def choose(pos,lm):
 global N,A,TT,H
 a=pos.split();b=w=k=0
 for i,c in enumerate(a[0]):
  if c in'bB':b|=1<<i
  if c in'wW':w|=1<<i
  if c in'BW':k|=1<<i
 s=a[1]=='w';q=int(a[2])
 if len(lm)<2:return lm[0]
 TT={};H={};ms=gen(b,w,k,s)
 if not ms:return lm[0]
 best=ms[0]
 for d in range(1,40):
  N=0;A=0;v=ab(b,w,k,s,d,-INF-1,INF+1,q,0)
  if A or N>LIM:break
  e=TT.get((b,w,k,s))
  if e:best=e[3]
  if v>INF-1000:break
 z=text(best)
 return z if z in lm else lm[0]
u=os.environ.get('MAKEFUN_ENV_URL','')+'/'
def post(p,o={}):
 try:
  with U.urlopen(U.Request(u+p,json.dumps(o).encode(),{'Content-Type':'application/json'}),timeout=30) as r:return json.load(r)
 except U.HTTPError as e:
  try:return json.load(e)
  except:return{}
 except Exception:return{}
while u!='/':
 st=post('game')
 if st.get('status')=='done':break
 if st.get('status')!='your_move':continue
 lm=list(st.get('legal_moves',[]))
 if not lm:continue
 mv=choose(st['position'],lm)
 if mv not in lm:mv=lm[0]
 while 1:
  r=post('move',{'game':st['game'],'move':mv})
  if isinstance(r,dict) and 'status'in r:break
  lm.remove(mv)
  if not lm:break
  mv=lm[0]
