from common import *
SKY=((.02,.05,.10),(.05,.15,.21),(.13,.30,.35)); MO=(.95,.92,.72); CR=(.76,.74,.58); LID=(.07,.17,.23); LIDL=(.16,.33,.38)
TS=(.84,.62,.47); JK=(.62,.26,.18); HILL=(.08,.17,.20); HL=(.22,.40,.42)
def sky(c,st=1,hy=1250,t=0):
    rect(c,-900,-900,2900,3900,lin(0,-200,0,hy,(0,SKY[0]),(.6,SKY[1]),(1,SKY[2]))); hatch(c,-600,-500,1700,500,28,-.5,8,INK,.30,ln=700); r=np.random.RandomState(9)
    for i in range(46 if st else 0):
        x,y=r.uniform(-250,1330),r.uniform(-250,1050); z=r.uniform(2.5,6)*(1+.25*math.sin(t*4+i)); ell(c,x,y,z,z,(.95,.95,.82),.85)
def cloud(c,x,y,s,a=.8):
    for k,(dx,dy,w) in enumerate([(0,0,520),(90,34,420),(-120,60,360)]): brush(c,[(x+s*(dx-w),y+s*dy),(x+s*dx,y+s*(dy-26)),(x+s*(dx+w),y+s*dy)],70*s,mix(SKY[1],INK,.35),a)
def moon(c,x,y,R,t,lid=0,ey=0,look=(0,0),pr=.24,glow=1,veins=None):
    """the moon; ey 0..1 turns it into an eye, lid 0..1 closes the sky over it"""
    veins=ey if veins is None else veins
    if glow: ell(c,x,y,R*2.3,R*2.3,rad(x,y,R*2.3,(0,(.95,.92,.65,.50*(1-lid))),(1,(.9,.9,.7,0))))
    if ey>.05 or lid>.02:   # the skin around it
        k=max(ey,ease(lid*3))
        for i in range(3): brush(c,[(x-R*(1.25+.1*i),y+R*.15),(x-R*.8,y-R*(.98+.17*i)),(x,y-R*(1.22+.19*i)),(x+R*.8,y-R*(.98+.17*i)),(x+R*(1.25+.1*i),y+R*.15)],R*.055,INK,.75*k)
        for i in range(3): brush(c,[(x-R*(1.05-.12*i),y+R*(.72+.12*i)),(x,y+R*(1.2+.17*i)),(x+R*(1.05-.12*i),y+R*(.72+.12*i))],R*.05,INK,.65*k)
    P=[(x+R*math.cos(a),y+R*math.sin(a)) for a in np.linspace(0,2*pi,17)[:-1]]
    Q=shape(c,P,MO,max(8,R*.035))
    with clip(c,Q):
        for a,b,z in[(-.55,-.4,.20),(.45,-.55,.14),(-.2,.62,.17),(.62,.35,.19),(-.72,.25,.10),(.1,-.75,.09),(.3,.75,.08),(-.05,-.05,.15)]:
            q=1-.75*ey; ell(c,x+a*R,y+b*R,z*R,z*R*.9,CR,q); brush(c,[(x+(a-z)*R,y+(b+.02)*R),(x+a*R,y+(b-z*.95)*R),(x+(a+z)*R,y+(b+.02)*R)],R*.03,INK,.55*q)
        poly(c,[(x+R*.5,y-R*1.2),(x+R*.78,y),(x+R*.35,y+R*1.2),(x+R*1.4,y+R*1.2),(x+R*1.4,y-R*1.2)],(.35,.40,.40),.45); hatch(c,x+R*.5,y-R*.8,x+R*1.0,y+R*.9,max(8,R*.06),-.9,max(3,R*.016),INK,.45,ln=R*.4)
        if veins>0:
            r=np.random.RandomState(5)
            for i in range(20):
                a=i/20*2*pi+r.uniform(-.12,.12); L=(.30+.28*r.rand())*veins; pts=[(x+math.cos(a+.07*math.sin(k*2+i))*R*(1.02-L*k/3),y+math.sin(a+.07*math.sin(k*2+i))*R*(1.02-L*k/3)) for k in range(4)]
                brush(c,pts,R*.045,(.70,.16,.13),.9,t0=1); b=pts[2]; brush(c,[pts[1],((pts[1][0]+b[0])/2+R*.03,(pts[1][1]+b[1])/2+R*.04),(b[0]+R*.09*math.sin(a),b[1]-R*.09*math.cos(a))],R*.025,(.70,.16,.13),.8,t0=.8)
        if ey>0:
            px,py=x+look[0]*R*.45,y+look[1]*R*.45; I=R*.50*ease(ey)
            ell(c,px,py,I*1.1,I*1.1,INK); ell(c,px,py,I,I,rad(px,py,I,(0,(.90,.58,.16)),(.7,(.62,.30,.10)),(1,(.24,.10,.08))))
            for i in range(26): a=i/26*2*pi; brush(c,[(px+math.cos(a)*I*.3,py+math.sin(a)*I*.3),(px+math.cos(a+.05)*I*.65,py+math.sin(a+.05)*I*.65),(px+math.cos(a)*I*.96,py+math.sin(a)*I*.96)],I*.06,INK if i%2 else (.98,.78,.34),.6)
            p=R*pr*ease(ey); ell(c,px,py,p,p*1.15,(.01,.01,.02)); ell(c,px-I*.36,py-I*.42,I*.15,I*.13,(1,1,.95),.95)
        poly(c,[(x-R*1.2,y-R*1.2),(x+R*1.2,y-R*1.2),(x+R,y-R*.55),(x,y-R*.78),(x-R,y-R*.55)],INK,.30*max(ey,lid))
        if lid>0:
            m=y+R*.16; a=lerp(y-R*1.25,m,lid); b=lerp(y+R*1.25,m,lid); cu=R*.30
            U=[(x-R*1.3,y-R*1.4),(x+R*1.3,y-R*1.4),(x+R*1.15,a-cu*.6),(x+R*.6,a+cu*.25),(x,a+cu*.6),(x-R*.6,a+cu*.25),(x-R*1.15,a-cu*.6)]
            D=[(x-R*1.3,y+R*1.4),(x+R*1.3,y+R*1.4),(x+R*1.15,b-cu*.6),(x+R*.6,b+cu*.25),(x,b+cu*.6),(x-R*.6,b+cu*.25),(x-R*1.15,b-cu*.6)]
            for Z in(D,U):
                q=shape(c,Z,LID,R*.05)
                with clip(c,q):
                    for k in range(1,6): yy=a+cu*.6-k*R*.19 if Z is U else b+cu*.6+k*R*.17; brush(c,[(x-R*.95,yy-cu*.9),(x,yy),(x+R*.95,yy-cu*.9)],R*.035,INK if k%2 else LIDL,.75)
            if lid>.9: brush(c,[(x-R*1.05,m-cu*.55),(x-R*.5,m+cu*.32),(x,m+cu*.6),(x+R*.5,m+cu*.32),(x+R*1.05,m-cu*.55)],R*.10,INK)
def hill(c,x,y,w,h,b,i=0,dark=0,nail=1):
    """a hill that is a finger; b 0 = hill, 1 = finger curling inward"""
    s=1 if x<540 else -1; col=mix(HILL,INK,dark)
    P0=(x,y+260); P1=(x-s*w*.10*b,y-h*.45); P2=(x+s*w*.18*b,y-h*.98); P3=(x+s*w*(.95*b),y-h*(1.05+.12*b))
    n=[]; Lh=[]; Rh=[]
    pts=[P0,P1,P2] if b<.03 else [P0,P1,P2,P3]
    ws=[w*lerp(.95,.60,b),w*lerp(.72,.56,b),w*lerp(.46,.50,b),w*.36][:len(pts)]
    for k,p in enumerate(pts):
        q0=pts[max(0,k-1)]; q1=pts[min(len(pts)-1,k+1)]; d=np.array([q1[0]-q0[0],q1[1]-q0[1]]); d=d/np.hypot(*d); Lh.append((p[0]+d[1]*ws[k],p[1]-d[0]*ws[k])); Rh.append((p[0]-d[1]*ws[k],p[1]+d[0]*ws[k]))
    tip=(pts[-1][0]+d[0]*ws[-1]*.9,pts[-1][1]+d[1]*ws[-1]*.9)
    Q=shape(c,Lh+[tip]+Rh[::-1],lin(0,y-h*1.2,0,y+100,(0,mix(HL,col,.35)),(.5,col),(1,mix(col,INK,.5))),12)
    with clip(c,Q):
        hatch(c,x-w*1.5,y-h*1.3,x+w*1.5,y+200,24,-.9,7,INK,.40,ln=150)
        for (p,q) in((pts[1],0),(pts[2],1)):
            for k in(-1,0,1): brush(c,[(p[0]-w*.42,p[1]+k*w*.13+8),(p[0],p[1]+k*w*.13-10),(p[0]+w*.42,p[1]+k*w*.13+8)],9,INK,.35+.5*b)
        brush(c,[(p[0]*.88+q[0]*.12,p[1]*.88+q[1]*.12) for p,q in zip(Lh,Rh)],16,(.70,.80,.66),.5)
    if b>.25 and nail:
        a=math.atan2(d[0],-d[1]); c.save(); c.translate(*pts[-1]); c.rotate(a); N=shape(c,[(-w*.24,w*.18),(-w*.26,-w*.15),(-w*.16,-w*.38),(0,-w*.46),(w*.16,-w*.38),(w*.26,-w*.15),(w*.24,w*.18),(0,w*.26)],(.62,.64,.50),9)
        with clip(c,N): poly(c,[(-w*.3,-w*.24),(0,-w*.32),(w*.3,-w*.24),(w*.3,-w*.6),(-w*.3,-w*.6)],(.20,.16,.13)); brush(c,[(-w*.14,w*.12),(-w*.16,-w*.10),(-w*.12,-w*.2)],10,(.95,.95,.8),.7)
        c.restore()
    r=np.random.RandomState(i+3)   # pine trees on the skin
    E=Lh+[tip]+Rh[::-1]; m=len(E)
    for k in range(12 if b<.25 else 8):
        u=r.uniform(.16,.84)*(m-1); j=int(u); f=u-j; X=lerp(E[j][0],E[j+1][0],f); Y=lerp(E[j][1],E[j+1][1],f)+8; dx,dy=E[j+1][0]-E[j][0],E[j+1][1]-E[j][1]; a=math.atan2(dy,dx)*.75; z=w*.115*r.uniform(.7,1.2)
        c.save(); c.translate(X,Y); c.rotate((a if abs(a)<2 else 0)*ease(b/.5)); c.scale(z/40,z/40)
        for q in range(3): poly(c,[(-30+q*7,4-q*28),(0,-52-q*28),(30-q*7,4-q*28)],mix((.05,.12,.12),INK,.3),sp=False)
        c.restore()
def hx(i): return [(40,300,330),(290,240,430),(540,235,470),(790,240,430),(1040,300,330)][i]
def hills(c,y,b=0,h=1.,only=9,t=0,j=0):
    for i in(2,1,3,0,4):
        x,w,H_=hx(i); bb=b[i] if hasattr(b,'__len__') else b; hill(c,x+j*math.sin(t*40+i),y,w,H_*h*(1+(.35,.28,.62,.28,.35)[i]*bb),bb*(1,.62,.22,.62,1)[i],i,.15 if i==2 else 0)
def hse(c,x,y,s,lit=1,k=0,col=(.12,.22,.26)):
    c.save(); c.translate(x,y); c.scale(s,s); h=(150,200,120)[k%3]; Q=quad(c,[(-75,-h),(75,-h),(75,60),(-75,60)],col,9)
    with clip(c,Q): rect(c,20,-h,90,h+80,INK,.4)
    quad(c,[(-98,-h+8),(0,-h-95),(98,-h+8)],(.24,.13,.13),9)
    if k%3==1: quad(c,[(30,-h-100),(56,-h-100),(56,-h-40),(30,-h-60)],col,7)
    for X in(-36,34): quad(c,[(X-19,-h+38),(X+19,-h+38),(X+19,-h+84),(X-19,-h+84)],(1,.78,.34) if lit else (.05,.09,.12),6)
    c.restore()
def town(c,y,s=1,lit=1,n=1,x0=540):
    r=np.random.RandomState(2)
    for row in range(n+1):
        for i in range(-5,6):
            z=s*(.72+.28*row); hse(c,x0+(i+.5*(row%2))*165*z,y+row*105*s+r.uniform(-12,12),z,lit and r.rand()<lit,r.randint(3))
        if row==0:
            c.save(); c.translate(x0+70*s,y-20); c.scale(s,s); quad(c,[(-50,-280),(50,-280),(50,40),(-50,40)],(.15,.26,.30),9); quad(c,[(-66,-275),(0,-450),(66,-275)],(.24,.13,.13),9); brush(c,[(0,-440),(0,-520)],9,t0=1,t1=1); ell(c,0,-215,26,26,(1,.8,.4)); c.restore()
def ground(c,y): Q=shape(c,[(-900,y),(0,y-14),(540,y+6),(1100,y-12),(2000,y),(2000,2900),(-900,2900)],(.05,.10,.12),9); hatch(c,-300,y,1400,y+900,26,-.4,7,INK,.5,ln=200)
def boy(c,x,y,s,t,b=1,**k):
    if b: body(c,x,y+415*s,s*.98,JK,'jacket',320)
    face(c,'teen',x,y,s,t=t,**k)
def nite(c,a=.35): full(c,(.50,.66,.76),MUL,a)
def wide(c,t,lid=0,ey=0,look=(0,0),R=345,b=0):
    sky(c,1,1250,t); moon(c,540,640,R,t,lid,ey,look); cloud(c,150,960,.7,.75); cloud(c,960,330,.6,.7); hills(c,1330,b,.72,t=t); ground(c,1400); town(c,1400,.92,1,2)
def s_blink(c,t,u,d):
    cam(c,1.0+.10*ease(u),540,840,t); l=ease((u-.24)/.13)*(1-ease((u-.56)/.15)); e=.55*ease((u-.60)/.25)
    wide(c,t,l,e if u>.5 else 0,(0,.35))
def scopeview(c,t,draw):
    draw(); c.save(); c.identity_matrix(); c.rectangle(0,0,W,H); c.arc(540,800,500,0,2*pi); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); fill(c,(.01,.015,.025)); c.restore()
    c.save(); c.identity_matrix(); c.new_path(); c.arc(540,800,500,0,2*pi); c.set_source_rgb(.30,.22,.12); c.set_line_width(20); c.stroke(); c.new_path(); c.arc(540,800,486,0,2*pi); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    for a in range(24): q=a/24*2*pi; brush(c,[(540+470*math.cos(q),800+470*math.sin(q)),(540+452*math.cos(q),800+452*math.sin(q)),(540+(425 if a%6==0 else 440)*math.cos(q),800+(425 if a%6==0 else 440)*math.sin(q))],6,INK,.7,t0=1,t1=1)
    c.restore()
def s_scope(c,t,u,d):
    if u<.46:
        k=ease(u/.15); cam(c,1.0+.10*u,540,900,t); sky(c,1,1250,t); moon(c,830,330,150,t,0,.0); hills(c,1330,0,.62); quad(c,[(-300,1330),(1400,1240),(1500,2600),(-300,2600)],(.24,.13,.13),12)
        for i in range(9): brush(c,[(-200+i*190,1330-i*10),(-240+i*200,1700),(-280+i*215,2200)],9,INK,.7)
        boy(c,350,900+(1-k)*160,.96,t,look=(.5,-.5),blink=0,mouth='flat' if u<.3 else 'worry',brow=.4,lit=1)
        for a in(-150,0,150): limb(c,[(690,1010),(690+a*.6,1300),(690+a,1640)],34,24,(.34,.24,.15),9)
        c.save(); c.translate(690,960+(1-k)*260); c.rotate(-1.03+.03*math.sin(t*3)); quad(c,[(-210,-34),(-60,-40),(-60,40),(-210,34)],(.70,.50,.20),10); quad(c,[(-70,-56),(190,-66),(190,66),(-70,56)],(.20,.40,.42),11); quad(c,[(180,-86),(390,-96),(390,96),(180,86)],(.28,.52,.52),11); rect(c,-60,14,440,44,INK,.35); brush(c,[(-50,-34),(180,-44),(370,-66)],14,(.8,.92,.86),.8); quad(c,[(376,-108),(412,-108),(412,108),(376,108)],(.70,.50,.20),9); c.restore()
        limb(c,[(470,1720),(640,1520),(668,1190+(1-k)*200)],150,92,JK,11); hand(c,676,1105+(1-k)*200,1.0,.35,fl=.55,spread=.05,skin=TS); nite(c,.2)
    else:
        v=(u-.46)/.54; cam(c,1.0+.12*v,540,800,t,5); scopeview(c,t,lambda:(sky(c,0),moon(c,560,820,560,t,0,0,veins=ease((v-.12)/.55))))
def s_look(c,t,u,d):
    e=ease((u-.02)/.22); k=ease((u-.34)/.10); cam(c,1.1+.16*ease((u-.4)/.5),540,800,t,5+8*(.4<u<.55)); lk=(lerp(-1.0,0,k)+.03*math.sin(t*17)*k,lerp(.75,0,k)); 
    scopeview(c,t,lambda:(sky(c,0),moon(c,540,800,540,t,0,e,lk,lerp(.30,.13,ease((u-.5)/.08)),veins=1)))
def dog(c,x,y,s,k,t,up=1):
    col=[(.42,.27,.18),(.60,.52,.42),(.16,.15,.18)][k]; c.save(); c.translate(x,y); c.scale(s,s)
    a=math.sin(t*2+k)*10*(1-up); brush(c,[(95,140),(190,120+a),(215,40+a)],44,INK); brush(c,[(95,140),(186,120+a),(208,50+a)],28,col)
    Q=shape(c,[(-70,-130),(70,-130),(125,60),(130,190),(60,210),(-60,210),(-130,190),(-125,60)],col,12)
    with clip(c,Q): poly(c,[(30,-150),(60,60),(30,230),(200,230),(200,-150)],INK,.45); hatch(c,-120,-100,120,200,18,1.2,6,INK,.45,ln=50); brush(c,[(-96,40),(-60,-90),(-20,-122)],14,(1,.95,.75),.6)
    c.save(); c.translate(0,-180); 
    shape(c,[(-34,-70),(34,-70),(26,-150),(0,-168),(-26,-150)],mix(col,INK,.2),10); ell(c,0,-160,17,13,INK)
    Q=shape(c,[(-92,0),(-80,-76),(0,-104),(80,-76),(92,0),(66,72),(-66,72)],col,12)
    with clip(c,Q): poly(c,[(20,-120),(50,0),(20,90),(150,90),(150,-120)],INK,.45); brush(c,[(-74,-20),(-50,-74),(0,-90)],13,(1,.95,.75),.6)
    for m in(-1,1): shape(c,[(m*62,-66),(m*112,-50),(m*(132-20*up),40+40*up),(m*96,70+30*up),(m*78,0)],mix(col,INK,.35),10)
    c.restore(); quad(c,[(-72,-112),(72,-112),(76,-84),(-76,-84)],(.75,.22,.16),7); c.restore()
def s_dogs(c,t,u,d):
    q=u<.34; cam(c,1.0+.14*ease(u),540,840,t,3+5*q); sky(c,1,1250,t); moon(c,540,470,280,t,0,.0 if q else ease((u-.45)/.2),(0,.7)); hills(c,1150,0,.55); ground(c,1160); town(c,1120,.62,.5,0)
    for y in(1230,1330): rect(c,-300,y,1700,46,INK); rect(c,-300,y+7,1700,32,(.34,.27,.22))
    for i in range(-2,12): x=i*110; quad(c,[(x,1180),(x+36,1140),(x+72,1180),(x+72,1600),(x,1600)],(.42,.34,.27),9); brush(c,[(x+52,1190),(x+50,1500)],9,INK,.4)
    for k,(x,s) in enumerate([(220,1.05),(560,1.22),(885,.98)]): dog(c,x,1290+(abs(math.sin(t*11+k))*-16 if q else 0),s,k,t,0 if q else 1)
    if q:
        for k,(x,y,r,a,b) in enumerate([(230,800,-.2,.0,.2),(850,860,.15,.10,.30),(500,760,.05,.20,.34)]):
            if a<=u<b: txt(c,'WOOF!',x,y,105,(1,.80,.30),edge=26,rot=r)
def s_cal(c,t,u,d):
    if u<.46:
        cam(c,1.02+.16*ease(u/.46),540,840,t); rect(c,-300,-300,1700,2700,(.20,.33,.33)); hatch(c,-300,-300,1400,2400,30,.9,8,INK,.3,ln=900); full(c,rad(200,500,1000,(0,(.4,.34,.2,.5)),(1,(0,0,0,0))),SCR)
        quad(c,[(150,330),(930,310),(945,1370),(140,1380)],(.90,.86,.70),13); quad(c,[(150,330),(930,310),(933,520),(147,535)],(.66,.20,.15),10); txt(c,'MOON',540,425,130,(.96,.92,.78),edge=0)
        for i in range(5): limb(c,[(230+i*155,345),(232+i*155,290),(240+i*155,342)],14,14,(.7,.72,.7),5)
        for r_ in range(4):
            for k in range(4):
                n=r_*4+k; x,y=250+k*193,635+r_*192; ell(c,x,y,66,66,INK); ell(c,x,y,58,58,(.10,.13,.17)); f=1-n/10.
                if n<10 and f>0:
                    with clip(c,np.array([(x+57*math.cos(a),y+57*math.sin(a)) for a in np.linspace(0,2*pi,30)])): ell(c,x,y,58,58,MO); ell(c,x+116*(f),y,60,62,(.10,.13,.17))
                if n<10: brush(c,[(x-70,y+64),(x,y),(x+70,y-64)],14,(.72,.18,.13))
        if u>.20: k=ease((u-.20)/.08); x,y=250+2*193,635+2*192; c.new_path(); c.arc(x,y,88,-1.2,-1.2+2*pi*k); c.set_source_rgb(.86,.16,.12); c.set_line_width(16); c.stroke()
        k=ease((u-.08)/.12); hand(c,lerp(1200,820,k),lerp(1700,1330,k),1.7,-.55,skin=TS,spread=.10)
    else:
        v=(u-.46)/.54; k=ease((v-.10)/.22); cam(c,1.0+.22*ease(v),540,840,t,4); rect(c,-300,-300,1700,2700,(.10,.19,.22)); hatch(c,-300,-300,1400,2400,28,.9,9,INK,.45,ln=900)
        Q=quad(c,[(90,150),(990,150),(990,1000),(90,1000)],SKY[1],16)
        with clip(c,Q): sky(c,1,1000,t); moon(c,740,430,215,t,0,1,(-.35,.9),.16)
        for P in([(90,150),(990,150)],[(90,1000),(990,1000)],[(90,150),(90,1000)],[(990,150),(990,1000)],[(540,150),(540,1000)]): limb(c,[P[0],((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2),P[1]],40,40,(.36,.30,.26),9)
        boy(c,400,1010,1.02,t,look=(lerp(-.1,.8,k),lerp(.3,-.8,k)),pr=lerp(24,13,k),eyes=1+.2*k,mouth='worry',brow=1.0*k,lit=1)
def tooth(c,x,y,w,h,s,a):
    P=[(x-w*.5,y-s*h),(x+w*.5,y-s*h),(x+w*.46,y-s*h*.3),(x+w*.2,y),(x-w*.2,y),(x-w*.46,y-s*h*.3)]
    c.push_group(); Q=shape(c,P,lin(0,y-s*h,0,y,(0,(.52,.46,.30)),(1,(.95,.90,.70))),8,n=6)
    with clip(c,Q): rect(c,x+w*.12,min(y,y-s*h)-10,w,h+20,INK,.35); brush(c,[(x-w*.28,y-s*h*.8),(x-w*.26,y-s*h*.2)],w*.09,(1,1,.9),.7)
    c.pop_group_to_source(); c.paint_with_alpha(a)
def jaws(c,x,y,W_,t,a=1,op=0.,n=9,h=150,stars=1,gum=1,sep=0):
    """two rows of star-tipped teeth; op = gap"""
    g=op*W_*.28
    if a>.02 and gum:
        Q=[(x-W_*1.08,y-h*.9),(x-W_*.5,y-h*1.25-g*.2),(x,y-h*1.35-g*.2),(x+W_*.5,y-h*1.25-g*.2),(x+W_*1.08,y-h*.9),(x+W_*.72,y+h*1.1+g),(x,y+h*1.55+g*1.25),(x-W_*.72,y+h*1.1+g)]
        c.push_group(); q=shape(c,Q,(.05,.015,.03),16)
        with clip(c,q):
            if op>.1: ell(c,x,y+h*1.3+g*1.1,W_*.45,h*.7+g*.2,(.42,.12,.13))
            for i in range(-n,n+1):
                u=i/n; X=x+u*W_; w=W_/n*.98; tooth(c,X,y-h*.10+u*u*-h*.35+16*(i%2),w,h*1.3,1,1); tooth(c,X+w*.5,y+h*.10+g*1.05-u*u*h*.55-12*(i%2),w,h*1.3,-1,1)
        c.pop_group_to_source(); c.paint_with_alpha(a)
    if stars:
        for i in range(-n,n+1):
            u=i/n; X=x+u*W_; w=W_/n*.98
            for sd,X_,Y in((-1,X,y-h*.10-u*u*h*.35+16*(i%2)),(1,X+w*.5,y+h*.10+g*1.05-u*u*h*.55-12*(i%2))):
                if op==0: Y+=sd*sep
                z=(7+3*math.sin(t*5+i*2)); ell(c,X_,Y,z*4,z*4,rad(X_,Y,z*4,(0,(1,1,.8,.7*stars)),(1,(1,1,.8,0)))); ell(c,X_,Y,z,z,(1,1,.9),stars); brush(c,[(X_,Y-z*3.2),(X_,Y),(X_,Y+z*3.2)],z*.7,(1,1,.85),stars); brush(c,[(X_-z*2.6,Y),(X_,Y),(X_+z*2.6,Y)],z*.7,(1,1,.85),stars)
def s_stars(c,t,u,d):
    k=ease((u-.52)/.36); cam(c,1.0+.35*ease(u),540,760,t,3); sky(c,0,1500,t); r=np.random.RandomState(9); f=1-ease((u-.10)/.30)
    for i in range(60): x,y=r.uniform(-100,1180),r.uniform(-100,1300); ell(c,x,y,5,5,(.95,.95,.82),.85*f)
    cloud(c,120,330,.8,.6*f); hills(c,1500,0,.5); jaws(c,540,760,395,t,.85*k,0,8,125,ease((u-.06)/.25),sep=85*(1-k)); town(c,1560,.7,.4,1)
def s_rain(c,t,u,d):
    cam(c,1.0+.12*ease(u),540,840,t,3); sky(c,0,1700,t); hatch(c,-300,-300,1400,2300,30,1.35,7,INK,.35,ln=600)
    w=ease((u-.52)/.10); boy(c,540,880,1.28,t,look=(0,lerp(-.95,-.6,w)),pr=lerp(22,13,w),eyes=1.1+.1*w,mouth='flat' if u<.5 else 'worry',brow=.5+.7*w,rot=.04,lit=-1)
    G=(.80,.88,.62)   # slow and thick
    for i,(x,y0,L,o) in enumerate([(395,660,560,.05),(690,610,640,.22),(560,520,250,.35),(310,900,380,.45),(770,900,430,.55),(470,1080,330,.68)]):
        k=ease((u-o)/.35)
        if k>0: e=y0+L*k; brush(c,[(x,y0-30),(x+8*math.sin(i),(y0+e)/2),(x+4,e)],52,INK,.8,t0=.05,t1=.9,pw=.35); brush(c,[(x,y0-26),(x+8*math.sin(i),(y0+e)/2),(x+4,e-4)],36,G,.95,t0=.05,t1=.9,pw=.35); ell(c,x+4,e,29,34,INK); ell(c,x+4,e,21,26,G); ell(c,x-3,e-8,7,9,(1,1,.95))
    r=np.random.RandomState(3)
    for i in range(22):
        q=(t*.75+r.rand())%1; x=r.uniform(-60,1140); y=-200+q*2100; L=90*r.uniform(.6,1.3); brush(c,[(x,y-L*1.6),(x,y-L*.5),(x,y)],20,INK,.7,t1=1); brush(c,[(x,y-L*1.5),(x,y-L*.5),(x,y)],11,G,.9,t1=1); ell(c,x,y,14,18,INK); ell(c,x,y,9,13,G)
    if w>0:
        for i in range(5): x=250+i*150; q=(t*.5+i*.23)%1; brush(c,[(x,1250-q*500),(x+40*math.sin(t+i),1130-q*500),(x-20,1010-q*500)],46,(.9,.95,.9),.22*w*(1-q))
def s_second(c,t,u,d):
    o=ease((u-.26)/.14); bl=ease((u-.62)/.05)*(1-ease((u-.70)/.06)); cam(c,1.0+.10*ease(u),540,800,t,3+12*(.26<u<.42)); sky(c,1,1250,t); L=(.35*0,.75) 
    if u>.06: moon(c,815,600,232,t,max(1-o,bl),1,(-.12,.75),.14,glow=o)
    moon(c,265,600,232,t,bl,1,(lerp(0,.12,o),.75),.14); 
    for k in(-1,1): brush(c,[(540+k*60,560),(540+k*50,800),(540+k*105,960)],26,INK,.5*o)
    hills(c,1330,.06+.1*o,.70,t=t); ground(c,1400); town(c,1400,.92,.6,2)
def s_hills(c,t,u,d):
    bs=[ease((u-.50-i*.05)/.30) for i in range(5)]; j=5 if u>.5 else 0; cam(c,1.0+.05*u,540,860,t,3+8*(u>.52)); sky(c,1,1150,t)
    hills(c,1290,[b*.85 for b in bs],1.18,t=t,j=j); ground(c,1330); town(c,1330,.86,.5,2)
    for i in range(5):
        x,w,H_=hx(i); a=.10+i*.075
        if a<u<.52: k=ease((u-a)/.03); txt(c,str(i+1),min(990,max(90,x)),1290-H_*1.18-140,140*(1.4-.4*k),(1,.80,.30),edge=32)
    if u>.5:
        r=np.random.RandomState(8); v=(u-.5)/.5
        for i in range(26): x=r.uniform(-50,1130); y=700+r.uniform(-200,200)+900*v*v*r.uniform(.6,1.4); z=r.uniform(10,30); shape(c,[(x-z,y),(x-z*.3,y-z*.8),(x+z*.8,y-z*.5),(x+z,y+z*.4),(x,y+z*.7)],HILL,6,n=3)
        for i in range(9): x=540+(i-4)*110+(i-4)*160*v; y=640-500*v+60*math.sin(i*2); w=36*math.sin(t*22+i); brush(c,[(x-46,y-w),(x-16,y-4),(x,y+6)],13); brush(c,[(x+46,y-w),(x+16,y-4),(x,y+6)],13)
def giant(c,t,op,ey=1,look=(0,.85)):
    x,y=540,560
    Q=shape(c,[(-160,-500),(1240,-500),(1330,200),(1230,700),(1010,1080),(760,1260),(540,1300),(320,1260),(70,1080),(-150,700),(-250,200)],lin(0,-200,0,1300,(0,(.05,.13,.18)),(.5,(.12,.27,.32)),(1,(.05,.12,.16))),18)
    with clip(c,Q):
        hatch(c,620,-200,1300,1250,26,-.9,9,INK,.5,ln=260); hatch(c,-250,-200,240,1200,30,.9,8,INK,.4,ln=200)
        for k in(-1,1):
            brush(c,[(540+k*70,430),(540+k*48,610),(540+k*92,700)],24,INK,.8); ell(c,540+k*46,722,26,17,INK,.9)
            for q in range(4): brush(c,[(540+k*(330+q*44),620+q*20),(540+k*(420+q*30),790+q*40),(540+k*(390+q*26),980+q*30)],13,INK,.6)
            for q in range(4): brush(c,[(540+k*60,70-q*70),(540+k*250,40-q*74),(540+k*500,110-q*80)],14,INK,.5)
    for k in(-1,1): moon(c,540+k*255,370,205,t,.18*(1-ey)+.06,1,(-k*.12+look[0],look[1]),.13,glow=.6)
    jaws(c,540,905,350,t,1,op,8,105,.9)
def s_hand(c,t,u,d):
    k=ease((u-.32)/.14); cam(c,lerp(1.55,1.0,k)+.10*ease((u-.5)/.5),540,lerp(1330,900,k),t,4+14*(.32<u<.55)); sky(c,1,1300,t)
    giant(c,t,1.0*ease((u-.46)/.22)+.05*math.sin(t*6),1)
    b=.85+.15*ease(u); q=ease((u-.45)/.5)
    # palm holding the town, fingers rising round it
    for i in(2,1,3): x,w,H_=hx(i)
    y=1500; 
    shape(c,[(-60,1420),(150,1330),(540,1300),(930,1330),(1140,1420),(1120,1760),(860,2060),(220,2060),(-40,1760)],mix(HILL,HL,.35),16); hatch(c,0,1400,1100,2000,26,-.5,8,INK,.5,ln=180)
    for m in((( 60,1560),(400,1500),(760,1570)),((140,1690),(540,1640),(980,1600)),((300,1830),(420,1700),(400,1560))): brush(c,list(m),18,INK,.8)
    town(c,1350,.50,.35,1)
    for i,(x,w,h) in enumerate([(-10,230,560),(150,190,330),(930,190,330),(1090,230,560)]): hill(c,x+(60*q if x<540 else -60*q),1560,w,h*(1+.12*q),b,i)
    hill(c,540,1700,190,150,0,9)
def s_wait(c,t,u,d):
    cam(c,1.0,540,840,t,3*(1-u)); wide(c,t,0,1-ease((u-.15)/.25),(0,.35*0+.6)); 
LOOP=1
F=dict(blink=s_blink,scope=s_scope,look=s_look,dogs=s_dogs,cal=s_cal,stars=s_stars,rain=s_rain,second=s_second,hills=s_hills,hand=s_hand,wait=s_wait)
