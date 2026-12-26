from common import *
RB=(.62,.52,.76); GS=(.88,.66,.52)
def tiles(c,dark=0):
    a,b=(.20,.40,.40),(.13,.28,.30); rect(c,-400,-400,1900,2900,lin(0,0,0,H,(0,mix(b,INK,.3)),(.5,a),(1,b)))
    for x in range(-360,1500,120): brush(c,[(x,-400),(x+2,900),(x,2400)],6,INK,.55,t0=1,t1=1)
    for y in range(-360,2400,120): brush(c,[(-400,y),(540,y+2),(1500,y)],6,INK,.55,t0=1,t1=1)
    r=np.random.RandomState(4)
    for i in range(30): x,y=-360+120*r.randint(0,15),-360+120*r.randint(0,20); poly(c,[(x+12,y+12),(x+56,y+12),(x+12,y+56)],(.75,.92,.88),.22,sp=False)
    for i in range(7): x,y=r.uniform(0,1080),r.uniform(0,1500); brush(c,[(x,y),(x+30,y+40),(x+14,y+90),(x+44,y+130)],6,INK,.8)
def mirror(c,cx,cy,rx,ry,draw,dim=0):
    P=[(cx+rx*math.cos(a),cy+ry*math.sin(a)) for a in np.linspace(0,2*pi,17)[:-1]]; P2=[(cx+(rx+58)*math.cos(a)*(1.03 if i%2 else 1),cy+(ry+58)*math.sin(a)*(1.03 if i%2 else 1)) for i,a in enumerate(np.linspace(0,2*pi,17)[:-1])]
    shape(c,P2,(.66,.47,.20),14); 
    for i,a in enumerate(np.linspace(0,2*pi,25)[:-1]): x,y=cx+(rx+30)*math.cos(a),cy+(ry+30)*math.sin(a); brush(c,[(x-14,y-8),(x,y+6),(x+14,y-8)],8,INK if i%2 else (.95,.78,.42),.9)
    Q=shape(c,P,lin(0,cy-ry,0,cy+ry,(0,(.22,.36,.40)),(1,(.10,.20,.24))),11)
    with clip(c,Q):
        for y in range(int(cy-ry)-40,int(cy+ry)+80,96): brush(c,[(cx-rx-40,y),(cx,y+2),(cx+rx+40,y)],4,INK,.35,t0=1,t1=1)
        draw()
        if dim: rect(c,cx-rx-20,cy-ry-20,2*rx+40,2*ry+40,(.03,.09,.14),dim)
        poly(c,[(cx-rx*.7,cy-ry),(cx-rx*.35,cy-ry),(cx-rx*.75,cy+ry),(cx-rx*1.1,cy+ry)],(.85,1,1),.12,sp=False); poly(c,[(cx-rx*.22,cy-ry),(cx-rx*.12,cy-ry),(cx-rx*.52,cy+ry),(cx-rx*.62,cy+ry)],(.85,1,1),.10,sp=False)
def girl(c,x,y,s,t,wave=None,brushing=0,b=1,**k):
    if b: body(c,x,y+440*s,s*.92,RB,'robe',300)
    face(c,'girl',x,y,s,t=t,**k)
    if wave is not None and wave>0:
        a=math.sin(t*7)*.32; yy=lerp(900,250,ease(wave))*s; limb(c,[(x+330*s,y+960*s),(x+400*s,y+yy+280*s),(x+345*s,y+yy+70*s)],120*s,80*s,RB,9); hand(c,x+342*s+a*40,y+yy,1.15*s,a,skin=GS,mir=1,ink=7)
    if brushing:
        q=math.sin(t*16)*16*s; limb(c,[(x+320*s,y+900*s),(x+330*s,y+560*s),(x+190*s+q,y+300*s)],120*s,80*s,RB,9); limb(c,[(x+30*s+q,y+196*s),(x+110*s+q,y+214*s),(x+190*s+q,y+240*s)],16*s,18*s,(.92,.35,.30),6); hand(c,x+200*s+q,y+262*s,1.0*s,-1.2,fl=.62,skin=GS,ink=7,spread=.04)
        for i in range(5): ell(c,x-30*s+i*18*s,y+(212+8*(i%2))*s,15*s,12*s,(.97,.98,.96))
def back(c,x,y,s,t,wave=0,dx=0):
    body(c,x,y+470*s,s,RB,'plain',330)
    Q=shape(c,[(x+s*a,y+s*b) for a,b in[(-262,-40),(-250,-240),(-130,-368),(40,-385),(200,-310),(270,-130),(300,200),(312,560),(200,620),(60,560),(-60,610),(-210,560),(-312,600),(-300,200)]],(.17,.09,.08),12)
    with clip(c,Q):
        for k in range(-8,9): brush(c,[(x+s*k*12,y-s*380),(x+s*k*32,y-s*60),(x+s*k*36,y+s*600)],13,(.38,.22,.17) if k%4==1 else INK,.8)
        brush(c,[(x-s*225,y-s*230),(x-s*150,y-s*330),(x-s*30,y-s*365)],20,(1,.86,.60),.6)
    if wave>0:
        a=math.sin(t*7)*.32; yy=lerp(900,120,ease(wave)); limb(c,[(x+s*320,y+s*960),(x+s*440,y+s*(yy+300)),(x+s*390,y+s*(yy+80))],130*s,90*s,RB,10); hand(c,x+s*390+a*40,y+s*yy,1.3*s,a,skin=mix(GS,INK,.15),mir=-1,ink=7)
def sink(c,y=1230):
    shape(c,[(140,y),(940,y),(980,y+60),(860,y+230),(540,y+290),(220,y+230),(100,y+60)],(.86,.88,.84),13); shape(c,[(230,y+30),(850,y+30),(780,y+110),(540,y+140),(300,y+110)],(.55,.64,.64),8); limb(c,[(540,y+20),(540,y-70),(540,y-110),(540,y-60)],34,28,(.70,.74,.74),8)
def lamp(c,on=1):
    limb(c,[(400,120),(540,116),(680,120)],26,26,(.66,.47,.20),8)
    for x in(420,540,660): ell(c,x,172,46,50,INK); ell(c,x,170,38,42,(1,.93,.66) if on else (.35,.40,.42)); 
    if on: ell(c,540,170,520,420,rad(540,170,520,(0,(1,.85,.5,.55)),(1,(1,.85,.5,0))))
def bath(c,t,refl,on=1,dim=0):
    tiles(c); mirror(c,600,760,370,470,refl,dim); lamp(c,on); sink(c,1330)
def s_late(c,t,u,d):
    cam(c,1.0+.08*ease(u),540,900,t); w1=ease((u-.18)/.12)*(1-ease((u-.55)/.1)); w2=ease((u-.56)/.12)
    bath(c,t,lambda:girl(c,640,800,.74,t,wave=w2,look=(-.2,0),mouth='flat')); back(c,250,1130,1.02,t,w1); full(c,rad(560,500,1000,(0,(.45,.40,.24,.32)),(1,(0,0,0,0))),SCR)
def s_blink(c,t,u,d):
    # comic split: her above, the reflection below
    cam(c,1.0,540,960,t,2); b1=1 if .50<u<.58 else 0; b2=1 if .80<u<.88 else 0
    c.save(); c.rectangle(-60,-60,1200,900); c.clip(); rect(c,-300,-300,1700,1300,lin(0,0,0,850,(0,(.52,.34,.20)),(1,(.30,.17,.14)))); hatch(c,-300,-300,1400,500,24,.9,9,INK,.4,ln=700); girl(c,540,470,1.18,t,look=(0,0),blink=b1,mouth='flat',brow=.2,lit=-1); c.restore()
    k=ease((u-.02)/.08); c.save(); c.translate(0,(1-k)*1200); c.rectangle(-60,850,1200,1200); c.clip(); rect(c,-300,800,1700,1300,lin(0,850,0,1920,(0,(.10,.24,.28)),(1,(.05,.12,.16)))); girl(c,540,1300,1.12,t,look=(0,0),blink=b2,mouth='flat',brow=.1,lit=1); full(c,(.62,.86,.92),MUL,0); rect(c,-60,850,1200,1200,(.10,.35,.42),.28); poly(c,[(120,850),(300,850),(60,2000),(-120,2000)],(.85,1,1),.12,sp=False); c.restore()
    brush(c,[(-60,856),(540,838),(1140,856)],30,INK,t0=1,t1=1); brush(c,[(-60,850),(540,832),(1140,850)],9,(.95,.90,.75),t0=1,t1=1)
def s_slower(c,t,u,d):
    cam(c,1.02+.06*u,540,900,t); bath(c,t,lambda:girl(c,640,800,.74,t,wave=ease((u-.80)/.08),look=(-.2,.1),mouth='flat')); back(c,250,1130,1.02,t,ease((u-.10)/.08)*(1-ease((u-.38)/.08)))
    full(c,rad(560,500,1000,(0,(.45,.40,.24,.3)),(1,(0,0,0,0))),SCR); n=[(.44,.70,'1 SEC',(.60,.88,1)),(.70,.80,'2 SEC',(1,.80,.30)),(.80,2,'5 SEC',(1,.36,.26))]
    for a,b,s,col in n:
        if a<=u<b: k=ease((u-a)/.03); c.save(); c.identity_matrix(); txt(c,s,540,280,150*(1.35-.35*k),col,edge=34,rot=-.05); c.restore()
def s_leave(c,t,u,d):
    off=u>.60; cam(c,1.0+.20*ease((u-.6)/.4),570,860,t); bath(c,t,lambda:girl(c,620,800,.74,t,brushing=1,look=(-.1,.1),mouth='flat'),on=not off,dim=.35 if off else 0)
    x=lerp(250,-900,ease((u-.66)/.26)); back(c,x,1130,1.02,t)
    if off: full(c,(.26,.42,.58),MUL,.85); full(c,rad(600,760,520,(0,(.16,.34,.42,.55)),(1,(0,0,0,0))),SCR)
    else: full(c,rad(560,500,1000,(0,(.45,.40,.24,.3)),(1,(0,0,0,0))),SCR)
def hallw(c,lit=1,vx=540,vy=800):
    rect(c,-400,-400,1900,2900,(.09,.09,.14)); G=lambda x,y,k:(vx+(x-vx)*k,vy+(y-vy)*k)
    poly(c,[(-500,2500),(1600,2500),G(1600,2500,.2),G(-500,2500,.2)],(.24,.15,.12),sp=False); poly(c,[(-500,-700),(1600,-700),G(1600,-700,.2),G(-500,-700,.2)],(.08,.08,.12),sp=False)
    for i in range(-4,5): p,q=G(540+i*230,2500,1),G(540+i*230,2500,.2); brush(c,[p,((p[0]+q[0])/2,(p[1]+q[1])/2),q],10,INK,.6,t0=1)
    ks=[1.3,.9,.62,.43,.30,.2]
    for i in range(5):
        a,b=ks[i],ks[i+1]
        for s in(-1,1):
            xo=540+s*640; quad(c,[G(xo,-300,a),G(xo,-300,b),G(xo,2200,b),G(xo,2200,a)],(.24,.22,.33),9); q=lambda u,y:G(xo,y,a+(b-a)*u); quad(c,[q(.25,430),q(.75,430),q(.75,2150),q(.25,2150)] if i%2 else [q(.3,560),q(.7,560),q(.7,900),q(.3,900)],(.26,.14,.12) if i%2 else (.48,.42,.28),7)
    quad(c,[G(-100,-300,.2),G(1180,-300,.2),G(1180,2200,.2),G(-100,2200,.2)],(.20,.19,.28),8)
    quad(c,[(470,690),(610,690),(610,1078),(470,1078)],(.55,.78,.78) if lit else (.06,.16,.20),9)
    if lit: ell(c,540,880,360,360,rad(540,880,360,(0,(.5,.8,.8,.5)),(1,(.5,.8,.8,0))))
def s_hall(c,t,u,d):
    cam(c,1.0+.1*ease(u),540,900,t); hallw(c); k=ease(u/.42); s=lerp(.55,1.14,k); y=lerp(860,850,k)+(math.sin(t*9)*10 if u<.42 else 0)
    o=u>.46; girl(c,540,y,s,t,look=(.0 if not o else lerp(0,.9,ease((u-.5)/.1)),0),mouth='flat' if not o else 'worry',brow=.0 if not o else .7,eyes=1 if not o else 1.12,pr=26 if not o else 19,blink=blink(t) if not o else 0,lit=-1); full(c,rad(200,700,900,(0,(.30,.24,.16,.4)),(1,(0,0,0,0))),SCR)
def s_back(c,t,u,d):
    k=ease(u); cam(c,1.0+2.0*k**1.5,540,880,t,6); hallw(c,0); 
    if u>.2: ell(c,540,850,34,56,(.18,.34,.40),.8); ell(c,540,850,22,42,(.03,.06,.09))
    r=.6+.4*math.sin(t*23)*math.sin(t*7); full(c,(.45,.52,.72),MUL,.6*r+.2)
def dark(c,t,z,cx,cy,refl):
    tiles(c); mirror(c,540,800,430,560,refl,.22); sink(c,1480); full(c,(.34,.50,.66),MUL,.75); full(c,rad(540,760,640,(0,(.20,.40,.48,.6)),(1,(0,0,0,0))),SCR)
def s_wait(c,t,u,d):
    cam(c,1.0+.30*ease(u),540,820,t,2); L=ease((u-.55)/.3)
    def R():
        girl(c,540,870,.92+.10*L,t,void=ease((u-.42)/.12),look=(0,0),pr=12,eyes=1.1,mouth='flat')
        if L>0:
            for k in(-1,1): hand(c,540+k*300,1060+(1-L)*400,1.25,k*.12,fl=1.15,skin=mix(GS,(.5,.7,.7),.3),mir=-k,ink=8,spread=.24)
    dark(c,t,1,540,800,R)
def s_smile(c,t,u,d):
    m=ease((u-.20)/.12); cam(c,1.30+.42*ease(u),540,870,t,2+3*m)
    def R():
        girl(c,540,870,1.02,t,void=1,look=(0,0),eyes=1.12,mouth='grin' if m>.05 else 'flat',mo=m*.6,rot=.05*m*math.sin(t*1.5))
        for k in(-1,1): hand(c,540+k*310,1090,1.25,k*.12,fl=1.15,skin=mix(GS,(.5,.7,.7),.3),mir=-k,ink=8,spread=.24)
    dark(c,t,1,540,800,R)
    for i in range(5):
        a=.42+i*.115
        if a<=u<a+.115: k=ease((u-a)/.03); c.save(); c.identity_matrix(); txt(c,str(5-i),540,270,250*(1.4-.4*k),(1,.36,.26),edge=38); c.restore()
def s_me(c,t,u,d):
    m=ease((u-.05)/.08); j=math.sin(t*33)*3; cam(c,1.0+.14*ease(u)+.1*m,540,840,t,4); rect(c,-300,-300,1700,2700,(.07,.13,.17)); hatch(c,-300,-300,1400,2200,26,.9,9,INK,.5,ln=900); speed(c,540,840,860,seed=int(t*8))
    girl(c,540+j,830,1.34,t,look=(0,0),pr=11,eyes=1.25,mouth='grin' if m>.1 else 'worry',mo=.35*m,brow=1.1,tears=m>.5,lit=1); full(c,rad(840,800,900,(0,(.42,.18,.14,.45)),(1,(0,0,0,0))),SCR)
F=dict(late=s_late,blink=s_blink,slower=s_slower,leave=s_leave,hall=s_hall,back=s_back,wait=s_wait,smile=s_smile,me=s_me)
