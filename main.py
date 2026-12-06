import json,os,sys,urllib.request as u
F="abcdefgh"
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
R=[]
for i in range(32):
 r,f=i>>2,((i&3)<<1)|((i>>2)&1);w=[]
 for a,b in D:
  x,y=r+a,f+b;s=x*4+(y>>1) if 0<=x<8 and 0<=y<8 and(x+y)%2==0 else -1
  X,Y=r+2*a,f+2*b;j=X*4+(Y>>1) if s>=0 and 0<=X<8 and 0<=Y<8 and(X+Y)%2==0 else -1
  w.append((s,j))
 R.append(w)
P={1:(0,1),3:(2,3),2:range(4),4:range(4)}
A=[0,2,4,6,10,16,26,40];C=[0,1,2,3,3,2,1,0]
def E(b,s):
 t=0;pb=pw=n=kb=kw=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i>>2;f=((i&3)<<1)|(r&1);c=p<=2
  if p==1:t+=100+A[r]+6*(r==0)+(-3+5*(2<=f<=5))
  elif p==2:kb+=1;t+=130+C[r]
  elif p==3:t-=100+A[7-r]+6*(r==7)+(-3+5*(2<=f<=5))
  else:kw+=1;t-=130+C[7-r]
  for d in P[p]:
   q=R[i][d][0]
   if q>=0 and not b[q]:
    if c:pb+=1
    else:pw+=1
 if n<=8:t+=(kb-kw)*50
 t+=(pb-pw)*5
 return t if s==0 else -t
def J(b,i,p,h,c,o):
 k=p<=2;y=0
 for d in P[p]:
  s,j=R[i][d]
  if j<0 or s<0:continue
  t=b[s]
  if t and(t<=2)!=k and not b[j]:
   b[s]=0;b[i]=0;b[j]=p
   if(p==1 and j>=28)or(p==3 and j<4):o.append((h+(j,),c+(s,)))
   else:
    q=len(o);J(b,j,p,h+(j,),c+(s,),o)
    if len(o)==q:o.append((h+(j,),c+(s,)))
   y=1;b[j]=0;b[s]=t;b[i]=p
 return y
def G(b,s):
 o=[];q=[]
 for i,p in enumerate(b):
  if p and(p<=2)==(s==0):
   J(b,i,p,(i,),(),o)
   for d in P[p]:
    t=R[i][d][0]
    if t>=0 and not b[t]:q.append(((i,t),()))
 return o or q
def D(b,m):
 h,c=m;p=b[h[0]];k=[(x,b[x]) for x in c]
 for x in c:b[x]=0
 b[h[0]]=0;z=h[-1];v=p
 if p==1 and z>=28:v=2
 elif p==3 and z<4:v=4
 b[z]=v;return(p,k,z)
def U(b,m,r):
 p,k,z=r;b[z]=0;b[m[0][0]]=p
 for x,q in k:b[x]=q
B=30000;I=10**9;n=0;T={};K=[[0,0] for _ in range(64)]
class O(Exception):pass
def S(b,s,d,a,e,y):
 global n;n+=1
 if n>B:raise O
 o=1-s;K_=(bytes(b),s,d);v=T.get(K_);t=None
 if v is not None and v[0]>=d:
  g,w=v[3],v[1];t=v[2]
  if g==0:return w
  if g==1:
   if w>=e:return w
   if w>a:a=w
  elif g==2:
   if w<=a:return w
   if w<e:e=w
 m=G(b,s)
 if not m:return -100000+y
 if d<=0:
  c=[x for x in m if x[1]]
  if not c:return E(b,s)
  r=-I
  for x in W(b,s,c,t,y):
   z=D(b,x)
   try:v=-S(b,o,-1,-e,-a,y+1)
   except O:U(b,x,z);raise
   U(b,x,z)
   if v>r:r=v
   if r>a:a=r
   if a>=e:break
  return r
 q=a;r=-I;z=None
 for j,x in enumerate(W(b,s,m,t,y)):
  z2=D(b,x)
  try:
   if j==0:v=-S(b,o,d-1,-e,-a,y+1)
   elif not x[1] and d>=3 and j>=4:
    v=-S(b,o,d-2,-a-1,-a,y+1)
    if v>a:v=-S(b,o,d-1,-e,-a,y+1)
   else:
    v=-S(b,o,d-1,-a-1,-a,y+1)
    if a<v<e:v=-S(b,o,d-1,-e,-a,y+1)
  except O:U(b,x,z2);raise
  U(b,x,z2)
  if v>r:r=v;z=x
  if r>a:a=r
  if a>=e:
   if not x[1]:
    k=K[y]
    if k[0]!=x:k[1]=k[0];k[0]=x
   break
 f=0 if r>q and r<e else(1 if r>=e else 2)
 T[K_]=(d,r,z,f)
 if len(T)>200000:T.clear()
 return r
def W(b,s,m,t,y=0):
 k=K[y]
 def f(x):
  h,c=x;v=0
  if t is not None and x==t:v+=100000
  for z in c:v+=300 if b[z] in(2,4)else 100
  if x==k[0]:v+=5000
  elif x==k[1]:v+=4000
  z=h[-1];p=b[h[0]]
  if(p==1 and z>=28)or(p==3 and z<4):v+=50
  return -v
 return sorted(m,key=f)
def V(b,s):
 global n
 m=G(b,s)
 if len(m)==1:return M(m[0])
 n=0;o=1-s;z=m[0];d=1
 while n<10000 and d<=16:
  a,e=-I,I;w=z;u=-I
  try:
   for j,x in enumerate(W(b,s,m,z,0)):
    r=D(b,x)
    try:
     if j==0:v=-S(b,o,d-1,-e,-a,1)
     else:
      v=-S(b,o,d-1,-a-1,-a,1)
      if a<v<e:v=-S(b,o,d-1,-e,-a,1)
    except O:U(b,x,r);raise
    U(b,x,r)
    if v>u:u=v;w=x
    if v>a:a=v
  except O:break
  z=w;d+=1
 return M(z)
def M(m):return ''.join(F[((x&3)<<1)|((x>>2)&1)]+str((x>>2)+1) for x in m[0])
def H(g,p):
 q=u.Request(g,data=json.dumps(p).encode(),method="POST")
 with u.urlopen(q,timeout=30) as r:return json.loads(r.read())
def main():
 a=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
 while True:
  g=H(a+"/game",{});t=g.get("status")
  if t=="done":return 0
  if t!="your_move":continue
  p=g["position"];b=['.bBwW'.index(x) for x in p[:32]];s=0 if p[33]=='b' else 1
  l=g.get("legal_moves")or[]
  v=V(b,s)
  if v not in l and l:v=l[0]
  H(a+"/move",{"game":g["game"],"move":v})
if __name__=="__main__":sys.exit(main())
