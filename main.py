import os,json,urllib.request as U
D=0xAA55AA55AA55AA55;O=(7,9,-9,-7)
def bits(x):
	while x:
		l=x&-x;yield l.bit_length()-1;x^=l
B=list(bits(D))
def DS(f,g,s):return[d for d in O if 0<=f+d<64 and abs((f+d)%8-f%8)==1 and(g or(d>0)==(s==0))]
def P(s):
	p=s.split();b=w=k=j=0
	for i,c in enumerate(p[0]):
		z=1<<B[i]
		if c in'bB':b|=z
		elif c in'wW':w|=z
		if c=='B':k|=z
		elif c=='W':j|=z
	return b,w,k,j,0 if p[1]=='b'else 1,int(p[2])
def F(st):
	b,w,k,j,s,q=st
	return''.join('B'if 1<<x&k else'b'if 1<<x&b else'W'if 1<<x&j else'w'if 1<<x&w else'.'for x in B)+' '+('b'if s==0 else'w')+' '+str(q)
def Z(m):return abs(int(m[3])-int(m[1]))==2
def G(st):
	if type(st)==str:st=P(st)
	b,w,k,j,s,q=st;o=[]
	def R(b,w,k,j,f,p,kg):
		ex=0;E=D&~(b|w);foe=w if not s else b
		ds=DS(f,kg,s)
		for d in ds:
			m=f+d;t=f+2*d
			if 0<=t<64 and abs(t%8-f%8)==2 and(1<<m)&foe and(1<<t)&E:
				ex=1;fb=1<<f;ft=1<<t;om=1<<m
				nb,nw,nk,nj=b&~fb,w&~fb,k&~fb,j&~fb
				if not s:nw&=~om;nj&=~om;nb|=ft
				else:nb&=~om;nk&=~om;nw|=ft
				cr=not kg and(t>=56 if not s else t<8)
				if kg or cr:
					if not s:nk|=ft
					else:nj|=ft
				if cr:o.append(p+(t,))
				else:R(nb,nw,nk,nj,t,p+(t,),kg)
		if not ex and len(p)>1:o.append(p)
	for f in bits(b if not s else w):R(b,w,k,j,f,(f,),bool((1<<f)&(k|j)))
	if not o:
		E=D&~(b|w)
		for f in bits(b if not s else w):
			ds=DS(f,bool((1<<f)&(k|j)),s)
			for d in ds:
				t=f+d
				if(1<<t)&E:o.append((f,t))
	return[''.join(chr(97+x%8)+str(x//8+1)for x in p)for p in o]
def L(st,m):
	t=type(st)==str
	if t:st=P(st)
	b,w,k,j,s,q=st
	p=[(ord(m[i+1])-49)*8+ord(m[i])-97 for i in range(0,len(m),2)]
	f=p[0];fb=1<<f;kg=bool(fb&(k|j));cap=0
	for x in p[1:]:
		tb=1<<x
		if abs(x//8-f//8)==2:
			cap=1;om=1<<((f+x)//2);b&=~om;w&=~om;k&=~om;j&=~om
		if not s:
			b=(b&~fb)|tb
			if kg:k=(k&~fb)|tb
		else:
			w=(w&~fb)|tb
			if kg:j=(j&~fb)|tb
		if not kg and(x>=56 if not s else x<8):
			if not s:k|=tb
			else:j|=tb
			kg=1
		f,fb=x,tb
	r=b,w,k,j,1-s,0 if cap else q+1
	return F(r)if t else r
def E(st):
	b,w,k,j,s,q=st;v=0
	for p,km,sg,home in((b,k,1,0),(w,j,-1,7)):
		for f in bits(p):
			r,c=divmod(f,8);fb=1<<f
			v+=sg*(300+6*(7-(abs(2*r-7)+abs(2*c-7))//2)if fb&km else 100+5*abs(r-home))
	return v if not s else-v
LIM=6000;M=100000;I=1<<30;T={};H={};N=0
class X(Exception):pass
def A(st,d,a,b,ply):
	global N
	N+=1
	if N>LIM:raise X
	if st[5]>=40:return 0
	key=st;e=T.get(key);bm=e[3]if e else''
	if e and e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=b)or(e[2]==-1 and e[1]<=a)):return e[1]
	ms=G(st)
	if not ms:return-M+ply
	c=Z(ms[0])
	if d<=0 and not c:return E(st)
	ms.sort(key=lambda m:(m!=bm,-H.get(m,0)))
	a0,best,bmv=a,-I,ms[0]
	for m in ms:
		v=-A(L(st,m),d-1,-b,-a,ply+1)
		if v>best:best,bmv=v,m
		if v>a:a=v
		if a>=b:
			if not c:H[m]=H.get(m,0)+max(d,1)**2
			break
	T[key]=(d,best,(best>=b)-(best<=a0),bmv)
	return best
def C(st,legal=None):
	global T,H,N
	T={};H={};N=0
	if type(st)==str:st=P(st)
	ms=G(st)
	if legal:
		ls=set(legal);ok=[m for m in ms if m in ls];ms=ok or sorted(ls)
	if not ms:return None
	c=Z(ms[0]);best=ms[0]
	for d in range(1,40):
		try:
			a,cur=-I,best
			for m in ms:
				v=-A(L(st,m),d-1,-I,-a,1)
				if v>a:a,cur=v,m
			best=cur
			ms.sort(key=lambda m:(m!=best,-H.get(m,0)))
		except X:break
		if a>=M-100:break
	return best
def post(u,p,o):return json.loads(U.urlopen(U.Request(u+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'}),timeout=5).read())
def bd(o):
	if type(o)==str and len(o.split())==3:return o
	if type(o)==dict:
		for v in o.values():
			r=bd(v)
			if r:return r
	return''
def run():
	u=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
	while u:
		try:
			g=post(u,'/game',{})
			if g.get('status')=='done':break
			s=bd(g)
			if not s:break
			lm=g.get('legal_moves',[])
			gid=g.get('game')or g.get('game_id')or g.get('id')or 0
			try:m=C(s,lm)
			except Exception:m=lm[0]if lm else None
			if m is None:post(u,'/resign',{'game':gid})
			else:post(u,'/move',{'game':gid,'move':m})
		except Exception:break
parse,fmt,gen,play,choose=P,F,G,L,C
if __name__=='__main__':run()
