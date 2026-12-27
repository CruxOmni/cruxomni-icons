"""CruxOmni and CruxMail logos, drawn from geometry. Nothing here is traced.
Emblem: a regular hexagon (radius 600) with fixed proportions; the three inner diagonals are parallel.
Wordmark: x-height 600, stem 220; C and O are cut from the same circle; C is cut at 30 degrees, the emblem's angle."""
import math
T=math.tan(math.radians(30)); H=600*math.cos(math.radians(30))
def n(v):
    s='%.2f'%v; s=s.rstrip('0').rstrip('.'); return '0' if s in('-0','') else s
def rounded(pts,r):
    """polygon; r=0 gives sharp corners, else the same true circular radius on every corner"""
    if not r: return [('L' if i else 'M',p) for i,p in enumerate(pts)]
    out=[];N=len(pts)
    for i in range(N):
        p0,p,p1=pts[i-1],pts[i],pts[(i+1)%N]
        a=(p0[0]-p[0],p0[1]-p[1]);b=(p1[0]-p[0],p1[1]-p[1]);la=math.hypot(*a);lb=math.hypot(*b)
        ang=math.acos((a[0]*b[0]+a[1]*b[1])/la/lb);t=r/math.tan(ang/2)
        s=(p[0]+a[0]/la*t,p[1]+a[1]/la*t);e=(p[0]+b[0]/lb*t,p[1]+b[1]/lb*t)
        out.append(('L' if i else 'M',s));out.append(('A',e,r))
    return out
SLOPE=0.6608  # the inner diagonals, about 33.5 degrees: the top piece widens to the right
def emblem(gap=62,r=0,k=1,dx=0,dy=0):
    """returns the three pieces: top, left, right. Locked proportions:
    the top piece's right edge is 40% of the height, the left piece 36% of the width, all three diagonals parallel"""
    m=SLOPE; cA=-163.3; cC=119.6; xm=-127   # xm: middle of the gap between left and right pieces
    v=gap*math.hypot(1,m); d=(v-44*math.hypot(1,m))/2; cA-=d; cB=cA+v; xb=xm-gap/2; xc=xm+gap/2
    x=-(600+cA)/(T+m); A=[(x,cA+x*m),(0,-600),(H,-300),(H,cA+H*m)]
    x=-(600+cB)/(T+m); B=[(-H,-300),(x,cB+x*m),(xb,cB+xb*m),(xb,600+xb*T),(-H,300)]
    x=(600-cC)/(T+m); C=[(xc,cC+xc*m),(x,cC+x*m),(0,600),(xc,600+xc*T)]
    res=[]
    for P in (A,B,C):
        d=''
        for c in rounded(P,r):
            q=c[1]; q=(q[0]*k+dx,q[1]*k+dy)
            d+= f'{c[0]}{n(q[0])} {n(q[1])}' if c[0]!='A' else f'A{n(c[2]*k)} {n(c[2]*k)} 0 0 1 {n(q[0])} {n(q[1])}'
        res.append(d+'Z')
    return res
# --- letters: lists of commands in font units, y up, x from the letter's own left edge
R,r_,CY=458,232,440
def ring():
    k=0.5522847498
    def circ(q,cw):
        c=q*k; s=1 if cw else -1
        return [('M',(R-q*s,CY)),('C',(R-q*s,CY+c),(R-c*s,CY+q),(R,CY+q)),('C',(R+c*s,CY+q),(R+q*s,CY+c),(R+q*s,CY)),
                ('C',(R+q*s,CY-c),(R+c*s,CY-q),(R,CY-q)),('C',(R-c*s,CY-q),(R-q*s,CY-c),(R-q*s,CY)),('Z',)]
    return circ(R,True)+circ(r_,False)
def arc(cx,cy,q,a0,a1):
    """circle arc as cubic pieces, degrees, y up"""
    N=max(1,math.ceil(abs(a1-a0)/90-1e-9));o=[]
    for i in range(N):
        t0=math.radians(a0+(a1-a0)*i/N);t1=math.radians(a0+(a1-a0)*(i+1)/N);k=4/3*math.tan((t1-t0)/4)*q
        o.append(('C',(cx+q*math.cos(t0)-k*math.sin(t0),cy+q*math.sin(t0)+k*math.cos(t0)),
                      (cx+q*math.cos(t1)+k*math.sin(t1),cy+q*math.sin(t1)-k*math.cos(t1)),(cx+q*math.cos(t1),cy+q*math.sin(t1))))
    return o
def pt(q,a): return (R+q*math.cos(math.radians(a)),CY+q*math.sin(math.radians(a)))
def cee(a=30):
    return [('M',pt(R,a))]+arc(R,CY,R,a,360-a)+[('L',pt(r_,360-a))]+arc(R,CY,r_,360-a,a)+[('Z',)]
S=220;X=600;TOP=612
def en(c=214):
    W=2*S+c;h=c/2;it=404
    return [('M',(0,0)),('L',(0,X)),('L',(S,X)),('L',(S,526)),
      ('C',(S+48,582),(S+116,TOP),(S+196,TOP)),('C',(W-88,TOP),(W,518),(W,352)),('L',(W,0)),('L',(W-S,0)),('L',(W-S,it-h))]+arc(S+h,it-h,h,0,180)+[('L',(S,0)),('Z',)]
def em(c=168):
    W=3*S+2*c;h=c/2;it=404;m=S+c+S/2;q=58
    return [('M',(0,0)),('L',(0,X)),('L',(S,X)),('L',(S,530)),
      ('C',(S+40,582),(S+96,TOP),(S+162,TOP)),('C',(S+240,TOP),(m+q-42,574),(m+q,504)),
      ('C',(m+q+46,574),(m+q+116,TOP),(m+q+196,TOP)),('C',(W-86,TOP),(W,516),(W,352)),
      ('L',(W,0)),('L',(W-S,0)),('L',(W-S,it-h))]+arc(W-S-h,it-h,h,0,180)+[('L',(W-S-c,0)),('L',(S+c,0)),('L',(S+c,it-h))]+arc(S+h,it-h,h,0,180)+[('L',(S,0)),('Z',)]
def you(c=210):
    W=2*S+c;h=c/2;ib=196;m=W/2;b=-14
    return [('M',(0,X)),('L',(S,X)),('L',(S,ib+h))]+arc(m,ib+h,h,180,360)+[('L',(W-S,X)),('L',(W,X)),('L',(W,282)),
      ('C',(W,92),(m+176,b),(m,b)),('C',(m-176,b),(0,92),(0,282)),('Z',)]
def ar(W=420):
    return [('M',(0,0)),('L',(0,X)),('L',(S,X)),('L',(S,518)),('C',(S+46,582),(S+118,616),(W,606)),
      ('L',(W,398)),('C',(S+86,416),(S,362),(S,262)),('L',(S,0)),('Z',)]
def ex():
    w=250;W=700;i=14   # w: stroke measured along the line, i: top is a little narrower than the bottom
    def line(p,q): return p,(q[0]-p[0],q[1]-p[1])
    def cross(l,m):
        (p,d),(q,e)=l,m;D=d[0]*e[1]-d[1]*e[0];t=((q[0]-p[0])*e[1]-(q[1]-p[1])*e[0])/D;return(p[0]+d[0]*t,p[1]+d[1]*t)
    a1=line((i,X),(W-w,0));a2=line((i+w,X),(W,0));b1=line((W-i-w,X),(0,0));b2=line((W-i,X),(w,0))
    return [('M',(i,X)),('L',(i+w,X)),('L',cross(a2,b1)),('L',(W-i-w,X)),('L',(W-i,X)),('L',cross(a2,b2)),('L',(W,0)),('L',(W-w,0)),('L',cross(a1,b2)),('L',(w,0)),('L',(0,0)),('L',cross(a1,b1)),('Z',)]
def eye():
    d=120;k=0.5522847498*d;cx=S/2;cy=898-d
    return [('M',(0,0)),('L',(0,X)),('L',(S,X)),('L',(S,0)),('Z',),('M',(cx-d,cy)),('C',(cx-d,cy+k),(cx-k,cy+d),(cx,cy+d)),('C',(cx+k,cy+d),(cx+d,cy+k),(cx+d,cy)),('C',(cx+d,cy-k),(cx+k,cy-d),(cx,cy-d)),('C',(cx-k,cy-d),(cx-d,cy-k),(cx-d,cy)),('Z',)]
def path(cmds,k,dx,dy):
    o=''
    for c in cmds:
        o+=c[0]+' '.join(f'{n(p[0]*k+dx)} {n(-p[1]*k+dy)}' for p in c[1:])
    return o
CAP=862
def emm():
    S2=224;W=1004;m=W/2;sl=(CAP-352)/(m-216);v=392;f=56
    y0=CAP-(S2-216)*sl-v
    return [('M',(0,0)),('L',(0,CAP)),('L',(216,CAP)),('L',(m,352)),('L',(W-216,CAP)),('L',(W,CAP)),('L',(W,0)),('L',(W-S2,0)),('L',(W-S2,y0)),
      ('L',(m+f,y0-(m-f-S2)*sl)),('L',(m-f,y0-(m-f-S2)*sl)),('L',(S2,y0)),('L',(S2,0)),('Z',)]
def ay():
    W=652;x=W-S;b=-12;k=0.5522847498;cx,cy,rx,ry=x-107,300,107,104
    return [('M',(x,X)),('L',(W,X)),('L',(W,0)),('L',(x,0)),('L',(x,74)),('C',(x-48,18),(x-114,b),(x-194,b)),('C',(88,b),(0,112),(0,300)),
      ('C',(0,488),(88,TOP),(x-194,TOP)),('C',(x-114,TOP),(x-48,582),(x,526)),('Z',),
      ('M',(cx-rx,cy)),('C',(cx-rx,cy-ry*k),(cx-rx*k,cy-ry),(cx,cy-ry)),('C',(cx+rx*k,cy-ry),(cx+rx,cy-ry*k),(cx+rx,cy)),
      ('C',(cx+rx,cy+ry*k),(cx+rx*k,cy+ry),(cx,cy+ry)),('C',(cx-rx*k,cy+ry),(cx-rx,cy+ry*k),(cx-rx,cy)),('Z',)]
def ell(): return [('M',(0,0)),('L',(0,CAP)),('L',(S,CAP)),('L',(S,0)),('Z',)]
LET={'M':emm,'a':ay,'l':ell,'C':cee,'r':ar,'u':you,'x':ex,'O':ring,'m':em,'n':en,'i':eye}
def layout():
    g=44
    x={};x['C']=0;x['r']=2*R*0.5+R*math.cos(math.radians(30))+30
    x['u']=x['r']+420+34;x['x']=x['u']+650+16;x['O']=x['x']+700+18;x['m']=x['O']+2*R+34
    x['n']=x['m']+996+g;x['i']=x['n']+654+g
    return x,x['i']+S+10
def mail_layout():
    x,_=layout(); x={k:x[k] for k in 'Crux'}
    x['M']=x['x']+700+30; x['a']=x['M']+1004+34; x['i']=x['a']+652+44; x['l']=x['i']+S+44
    return x,x['l']+S
def wordmark(k=1,dx=0,dy=0,second='Omni'):
    x,w=layout() if second=='Omni' else mail_layout()
    c=''.join(path(LET[l](),k,dx+x[l]*k,dy) for l in 'Crux'); o=''.join(path(LET[l](),k,dx+x[l]*k,dy) for l in second)
    return c,o,w*k
