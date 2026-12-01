import os,json,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL")
P=[ord(c)-50 for c in '1:6:2221377469958<<9=@@<ABBB2221']
W=[ord(c)-50 for c in ',25/285/28;58>;55;>85;82/582/52,']
S=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  a=(1,-1)[d>1];b=(-1,1)[d%2];x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+y//2
R=[(0,1),(2,3),(0,1,2,3)]
C=(0xF<<28,0xF)
K=0xFFFFFFFF
N=[0];T={}
L=[[0,0] for _ in range(128)]
class X(Exception):pass
def D(k,s):return R[2 if k else s]
def F(o,q,k,h,t,c,z,s):
 j=0
 for d in D(k,s):
  m=S[q][d]
  l=S[m][d] if m>=0 else -1
  if l<0 or h>>l&1:continue
  if not t>>m&1:continue
  j=1;w=c|1<<m
  if not k and C[s]>>l&1:z.append(o|l<<5|w<<10|1<<42)
  else:F(o,l,k,h^1<<m,t^1<<m,w,z,s)
 if not j and c:z.append(o|q<<5|c<<10)
def G(a,b,c,d,s):
 e,f,g,h=(a,b,c,d) if s==0 else (c,d,a,b)
 u=e|f;t=g|h;o=u|t;z=[];x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l
  F(q,q,f>>q&1,o^l,t,0,z,s)
 if z:return z,[]
 y=[];x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l
  k=f>>q&1
  for d in D(k,s):
   w=S[q][d]
   if w>=0 and not o>>w&1:y.append(q|w<<5|(1<<42 if not k and C[s]>>w&1 else 0))
 return [],y
def A(a,b,c,d,s,m):
 if s:a,b,c,d=c,d,a,b
 f=m&31;t=m>>5&31;x=m>>10&K;z=m>>42
 p=a&~(1<<f);q=b&~(1<<f)
 if z or b>>f&1:q|=1<<t
 else:p|=1<<t
 return (p,q,c&~x,d&~x) if s==0 else (c&~x,d&~x,p,q)
def V(a,b,c,d):
 s=p=0
 for u,v,w in ((a|b,b,1),(c|d,d,-1)):
  m=u
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l
   z=31-q if w<0 else q
   if v>>q&1:s+=w*130;p+=w*W[z]
   else:s+=w*100;p+=w*P[z]
 n=(a|b|c|d).bit_count()
 return s+p+s*(24-n)//96
def B(v,t):
 return v-t if v>99000 else v+t if v<-99000 else v
def Z(a,b,c,d,y,p,q,r,t,n):
 N[0]+=1
 if N[0]>16000:raise X
 if n>=40:return 0
 k=(a,b,c,d,y,n);e=T.get(k);v=0
 if e and e[0]>=p:
  v=e[3];i=B(e[1],t)
  if e[2]==1:return i
  if e[2]==2 and i>q:q=i
  elif e[2]==3 and i<r:r=i
  if q>=r:return i
 z,y2=G(a,b,c,d,y)
 if not z and not y2:return -100000+t
 if p<=0 and not z:
  y2=[m for m in y2 if m>>42]
  if not y2:
   v=V(a,b,c,d);return v if y==0 else -v
  o=y2
 else:o=z+y2 if p>0 else z
 h=d if y==0 else b
 l=L[t]
 def O(m):
  if m==v:return 1<<30
  c=m>>10&K
  if c:return 10000+(c&h).bit_count()*130+(c&~h).bit_count()*100+(m>>42)*50
  if m==l[0]:return 9000
  if m==l[1]:return 8000
  return 0
 o.sort(key=O,reverse=True)
 u=-100001;w=o[0];f=3
 for j,m in enumerate(o):
  x=A(a,b,c,d,y,m);g=m>>10&K;d2=p-1
  if not g and j>3 and p>2:d2=p-2
  s=-Z(*x,y^1,d2,-r,-q,t+1,0 if g else n+1)
  if d2<p-1 and s>q:s=-Z(*x,y^1,p-1,-r,-q,t+1,0 if g else n+1)
  if s>u:u=s;w=m
  if s>q:q=s;f=1
  if q>=r:
   f=2
   if not g:
    if l[0]!=m:l[1]=l[0];l[0]=m
   break
 T[k]=(p,B(u,t),f,w)
 return u
def O(a,b,c,d,y,n):
 z,y2=G(a,b,c,d,y);o=z+y2
 if len(o)==1:return o[0]
 N[0]=0;u=o[0]
 try:
  for p in range(1,15):
   q=-100001;w=u
   for m in o:
    x=A(a,b,c,d,y,m)
    s=-Z(*x,y^1,p-1,-100000,-q,1,0 if m>>10&K else n+1)
    if s>q:q=s;w=m
   u=w
 except X:pass
 return u
def Y(q):
 r=q//4;return "abcdefgh"[q%4*2+r%2]+str(r+1)
def I(a,b,c,d,y,m):
 f=m&31;t=m>>5&31;x=m>>10&K
 if not x:return Y(f)+Y(t)
 e,g,h,i=(a,b,c,d) if y==0 else (c,d,a,b)
 u=e|g;v=h|i;k=g>>f&1
 def j(q,o,w,p):
  if q==t and w==x:return p
  for d in D(k,y):
   z=S[q][d]
   l=S[z][d] if z>=0 else -1
   if l<0 or o>>l&1:continue
   if not v>>z&1 or w>>z&1:continue
   w2=w|1<<z
   if not k and C[y]>>l&1:
    if l==t and w2==x:return p+Y(l)
    continue
   r=j(l,o^1<<z,w2,p+Y(l))
   if r:return r
  return None
 p=j(f,u,0,Y(f))
 return p if p else Y(f)+Y(t)
def p(a,d):
 return json.load(u.urlopen(u.Request(E+a,data=json.dumps(d).encode())))
def r(s):
 f=s.split();z=[0,0,0,0]
 for i,ch in enumerate(f[0]):
  if ch!='.':z['bBwW'.index(ch)]|=1<<i
 return *z,0 if f[1]=='b' else 1,int(f[2])
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  a,b,c,d,y,n=r(g["position"])
  m=O(a,b,c,d,y,n)
  s=I(a,b,c,d,y,m)
  l=g["legal_moves"]
  if s not in l:s=next((x for x in l if x[:2]==s[:2] and x[-2:]==s[-2:]),l[0])
  g=p("/move",{"game":g["game"],"move":s})
