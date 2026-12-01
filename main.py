import json as J,os,urllib.request as Q
U=os.getenv("MAKEFUN_ENV_URL")
K=2**32-1
I=10**5
M="1:6:2221377469958<<9=@@<ABBB2221"
W=",25/285/28;58>;55;>85;82/582/52,"
S=[[(r+a)*4+(f+b)//2 if 0<=r+a<8 and 0<=f+b<8 else -1 for a,b in((1,-1),(1,1),(-1,-1),(-1,1))]for r in range(8)for c in range(4)for f in[c*2+r%2]]
C=15<<28,15
N=[0];T={};Z=[0]*256
class E(Exception):pass
D=(range(2),range(2,4)),(range(4),range(4))
def F(a,q,k,o,t,p,c,s):
 j=0
 for d in D[k][s]:
  m=S[q][d]
  if m<0:continue
  l=S[m][d]
  if l<0 or o>>l&1 or not t>>m&1:continue
  j=1
  v=p|1<<m
  if not k and C[s]>>l&1:c.append(a|l<<5|v<<10|1<<42)
  else:F(a,l,k,o^1<<m,t^1<<m,v,c,s)
 if not j and p:c.append(a|q<<5|p<<10)
def G(b,c,w,x,s):
 p,q,t,r=(b,c,w,x)if s==0 else(w,x,b,c)
 u=p|q;h=t|r;o=u|h;z=[]
 y=u
 while y:
  l=y&-y;v=l.bit_length()-1;y^=l
  F(v,v,q>>v&1,o^l,h,0,z,s)
 if z:return z,[]
 n=[]
 y=u
 while y:
  l=y&-y;v=l.bit_length()-1;y^=l
  k=q>>v&1
  for d in D[k][s]:
   a=S[v][d]
   if a>=0 and not o>>a&1:n.append(v|a<<5|(not k and C[s]>>a&1)<<42)
 return[],n
def y(b,c,w,x,s,m):
 f=m&31;t=m>>5&31;d=m>>10&K;r=m>>42
 o,p=(b,c)if s==0 else(w,x)
 q,e=(w,x)if s==0 else(b,c)
 n=o&~(1<<f);k=p&~(1<<f)
 if r or p>>f&1:k|=1<<t
 else:n|=1<<t
 return(n,k,q&~d,e&~d)if s==0 else(q&~d,e&~d,n,k)
def V(b,c,w,x):
 s=p=0
 for B,K,g in((b,c,1),(w,x,-1)):
  m=B|K
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l
   v=q if g>0 else 31-q
   k=K>>q&1;s+=g*(130 if k else 100);p+=g*(ord(W[v]if k else M[v])-50)
 n=(b|c|w|x).bit_count()
 return s+p+s*(24-n)//96
def A(b,c,w,x,s,d,a,h,p,n):
 N[0]+=1
 if N[0]>16000:raise E
 if n>=40:return 0
 e=(b,c,w,x,s,n)
 q=T.get(e);t=0
 if q and q[0]>=d:
  t=q[3]
  v=q[1]+p*(q[1]<-I+1000)-p*(q[1]>I-1000)
  if q[2]<2:return v
  if q[2]==2 and v>a:a=v
  elif q[2]==3 and v<h:h=v
  if a>=h:return v
 z,J2=G(b,c,w,x,s)
 if not(z or J2):return -I+p
 if d<=0 and not z:
  k=[m for m in J2 if m>>42]
  if not k:
   v=V(b,c,w,x)
   return v if s==0 else -v
  m=k
 else:m=z+J2 if d>0 else z
 o=x if s==0 else c
 u=2*p
 def S_(m):
  if m==t:return 1<<30
  q=m>>10&K
  if q:return 10000+(q&o).bit_count()*130+(q&~o).bit_count()*100+(m>>42)*50
  if m==Z[u]:return 9000
  if m==Z[u+1]:return 8000
  return 0
 def C2(D2):return -A(*q,s^1,D2,-h,-a,p+1,(n+1)*(not v))
 m.sort(key=S_,reverse=1)
 B=-I-1;W2=m[0];f=3
 for i,m2 in enumerate(m):
  q=y(b,c,w,x,s,m2)
  v=(m2>>10)&K;D2=d-1
  if not v and i>=4 and d>=3 and m2 not in(t,Z[u],Z[u+1]):D2=d-2
  r=C2(D2)
  if D2<d-1 and r>a:r=C2(d-1)
  if r>B:B=r;W2=m2
  if r>a:a=r;f=1
  if a>=h:
   f=2
   if not v:
    if Z[u]!=m2:Z[u+1]=Z[u];Z[u]=m2
   break
 v2=B+p*(B>I-1000)-p*(B<-I+1000)
 T[e]=(d,v2,f,W2)
 return B
def R(b,c,w,x,s,n):
 z,J2=G(b,c,w,x,s)
 m=z+J2
 if len(m)==1:return m[0]
 N[0]=0;B=m[0]
 try:
  for d in range(1,15):
   a=-I-1;F2=B
   for o in m:
    q=y(b,c,w,x,s,o)
    t=-A(*q,s^1,d-1,-I,-a,1,(n+1)*(not(o>>10&K)))
    if t>a:a=t;F2=o
   B=F2
 except E:pass
 return B
H=lambda q:"abcdefgh"[q%4*2+q//4%2]+str(q//4+1)
def P(b,c,w,x,s,m):
 f=m&31;t=m>>5&31;d=m>>10&K
 if not d:return H(f)+H(t)
 p,q,r,o=(b,c,w,x)if s==0 else(w,x,b,c)
 u=p|q;h=r|o;k=q>>f&1
 def w2(a,O,T,v,pa):
  if a==t and v==d:return pa
  for z in D[k][s]:
   n=S[a][z]
   if n<0:continue
   l=S[n][z]
   if l<0 or O>>l&1 or not T>>n&1:continue
   e=v|1<<n
   if not k and C[s]>>l&1:
    if l==t and e==d:return pa+[l]
    continue
   x=w2(l,O^1<<n,T^1<<n,e,pa+[l])
   if x:return x
  return None
 z=w2(f,u,h,0,[f])
 return "".join(H(v) for v in z)if z else H(f)+H(t)
def O(p,b):
 r=Q.Request(U+p,J.dumps(b).encode(),{"content-type":"application/json"})
 with Q.urlopen(r)as s:return J.load(s)
def X(o):
 a=o.split();V2=[0]*4
 for i,h in enumerate(a[0]):
  j='bBwW'.find(h)
  if j>=0:V2[j]|=1<<i
 return *V2,int(a[1]!='b'),int(a[2])
while True:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,c,w,x,s,n=X(g["position"])
  m=R(b,c,w,x,s,n)
  t=P(b,c,w,x,s,m)
  l=g["legal_moves"]
  if t not in l:
   f=t[:2];e=t[-2:]
   t=next((v for v in l if f+e==v[:2]+v[-2:]),l[0])
  g=O("/move",{"game":g["game"],"move":t})
