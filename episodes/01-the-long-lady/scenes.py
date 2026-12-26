from eng import *
def rain(c,t,n=90,a=.35,sl=.12,sp=2200,col=(.75,.9,.9)):
    r=np.random.RandomState(5); c.save(); c.identity_matrix(); c.scale(S['k'],S['k'])
    for i in range(n):
        x=r.uniform(-100,W+200); l=r.uniform(50,130); y=(r.uniform(0,H+200)+t*sp*r.uniform(.8,1.2))%(H+200)-150
        c.move_to(x-sl*y,y); c.line_to(x-sl*(y+l),y+l); c.set_line_width(r.uniform(1.5,3.5)); c.set_source_rgba(*col,a*r.uniform(.4,1)); c.stroke()
    c.restore()
def cam(c,z=1,x=W/2,y=H/2,t=0,sh=3,rot=0):
    c.translate(W/2+sh*math.sin(t*1.9)+sh*.6*math.sin(t*3.3+1),H/2+sh*math.sin(t*2.3+2)); c.rotate(rot+sh*.0004*math.sin(t*1.3)); c.scale(z,z); c.translate(-x,-y)
def sky(c,x,y,w,h,dawn=0):
    c.rectangle(x,y,w,h); fill(c,lin(0,y,0,y+h,(0,mix((.03,.10,.14),(.22,.30,.36),dawn)),(.6,mix((.09,.27,.29),(.80,.50,.30),dawn)),(1,mix((.30,.46,.36),(.98,.80,.45),dawn))))
def window(c,x,y,w,h,t,dawn=0,moon=True,fl=0):
    shape(c,[(x-46,y-46),(x+w+46,y-46),(x+w+46,y+h+40),(x-46,y+h+40)],(.23,.17,.15),11,sp=False)
    c.save(); c.rectangle(x,y,w,h); c.clip(); sky(c,x,y,w,h,dawn)
    if moon and dawn<.6:
        mx,my=x+w*.72,y+h*.24; ell(c,mx,my,330,330,rad(mx,my,330,(0,(1,.95,.6,.55*(1-dawn))),(1,(1,.95,.6,0)))); ell(c,mx,my,84,84,(.97,.92,.68),1-dawn); ell(c,mx-22,my+16,17,14,(.8,.74,.5),(1-dawn)); ell(c,mx+28,my-24,11,10,(.8,.74,.5),(1-dawn))
    for i,(cx,cy,r_) in enumerate([(.2,.3,90),(.38,.34,70),(.9,.42,80),(.7,.47,60)]):
        xx=x+((cx*w+t*14)%(w*1.3))-w*.1; ell(c,xx,y+cy*h,r_*2.1,r_*.36,mix((.10,.22,.25),(.75,.50,.40),dawn),.75)
    r=np.random.RandomState(8); xx=x
    while xx<x+w:
        ww=r.uniform(50,110); hh=r.uniform(.12,.34)*h; c.rectangle(xx,y+h-hh,ww,hh); fill(c,mix((.03,.07,.09),(.25,.22,.26),dawn))
        for k in range(int(hh/34)):
            if r.rand()<.4: c.rectangle(xx+r.uniform(8,ww-18),y+h-hh+14+k*34,11,15); fill(c,(.95,.78,.35),.75*(1-dawn))
        xx+=ww
    if fl: c.rectangle(x,y,w,h); fill(c,(.9,1,.95),fl*.75)
    c.restore()
    for a,b in(((x+w/2,y-4),(x+w/2,y+h+4)),((x-4,y+h*.46),(x+w+4,y+h*.46))): limb(c,[a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],24,24,(.27,.20,.17),6)
    for q in((x,y,x+w,y),(x,y,x,y+h),(x+w,y,x+w,y+h),(x,y+h,x+w,y+h)): brush(c,[(q[0],q[1]),((q[0]+q[2])/2,(q[1]+q[3])/2),(q[2],q[3])],9,t0=.8,t1=.8)
    shape(c,[(x-80,y+h+36),(x+w+80,y+h+36),(x+w+92,y+h+86),(x-92,y+h+86)],(.33,.24,.19),10,sp=False)
def curtain(c,x,y,w,h,t,m=1):
    s=math.sin(t*1.1)*14
    Q=shape(c,[(x,y),(x+m*w,y),(x+m*(w*.9+s*.4),y+h*.35),(x+m*(w*.62+s),y+h*.7),(x+m*(w*.8+s*1.6),y+h),(x-m*30,y+h+10),(x-m*30,y)],(.42,.17,.15),11)
    with clip(c,Q):
        for k in range(5):
            f=k/5; brush(c,[(x+m*w*f,y),(x+m*(w*f*.95+s*.3),y+h*.4),(x+m*(w*f*.72+s),y+h*.75),(x+m*(w*f*.9+s*1.5),y+h)],22,(.17,.06,.09),.8,pw=.3)
def room(c,wall=(.13,.25,.27)):
    c.rectangle(-300,-300,W+600,H+600); fill(c,lin(0,0,0,H,(0,mix(wall,INK,.45)),(.6,wall),(1,mix(wall,INK,.55))))
    r=np.random.RandomState(2)
    for x in range(-280,W+300,90): brush(c,[(x,-300),(x+4,700),(x,H+300)],5,INK,.4,t0=.8,t1=.8)
    for i in range(26):
        x,y=r.uniform(-100,W+100),r.uniform(0,H); brush(c,[(x,y),(x+r.uniform(-20,20),y+30),(x+r.uniform(-30,30),y+r.uniform(50,110))],5,INK,.4)
    hatch(c,-300,-300,W+600,260,20,.9,8,INK,.55,ln=600)
def kid_back(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    a=math.sin(t*5.2)*.38
    limb(c,[(210,330),(330,250),(350,90)],96,60,(.80,.60,.22),9); 
    for k in range(3): brush(c,[(300,240-k*50),(335,225-k*50),(385,240-k*50)],18,(.40,.22,.16))
    hand(c,350+math.sin(a)*60,30,1.0,a,mir=1,skin=(.62,.42,.36))
    torso(c,0,240,1,'kid',250,back=1)
    for k in(-1,1): shape(c,[(k*205,-10),(k*262,-22),(k*278,40),(k*250,104),(k*195,96)],mix(SKIN,SKD,.5),8)
    L=[(-190,60,60),(-110,130,66),(0,150,70),(110,130,66),(190,60,60),(-215,-40,64),(215,-40,64),(-120,20,90),(0,30,100),(120,20,90),(-60,-90,100),(70,-90,100),(0,-190,100)]+CURL
    L=sorted(L,key=lambda q:-q[1]); curls(c,L)
    for x_,y_ in((-180,-250),(-60,-385),(60,-388),(180,-262)): brush(c,[(x_-40,y_+22),(x_,y_-4),(x_+40,y_+20)],12,(.95,.88,.55),.85)
    c.restore()
def s_wave(c,t,u,d):
    cam(c,1.02+.16*ease(u),540,900,t); room(c)
    window(c,240,250,600,860,t); curtain(c,120,190,230,1080,t); curtain(c,960,190,230,1080,t+1,-1)
    limb(c,[(40,186),(540,180),(1040,186)],22,22,(.45,.32,.18),7)
    c.rectangle(-300,1460,W+600,900); fill(c,lin(0,1460,0,H,(0,(.20,.14,.14)),(1,(.06,.05,.07)))); brush(c,[(-300,1460),(540,1458),(1400,1460)],14,t0=1,t1=1)
    poly(c,[(300,1500),(800,1500),(1000,2100),(80,2100)],(.75,.80,.50),.22,sp=False)
    kid_back(c,540,1150,.82,t)
    full(c,rad(620,560,900,(0,(.55,.62,.30,.42)),(1,(0,0,0,0))),SCR)
FH=330
def lady_climb(c,x,y,t,s=1.):
    """back view, clinging; grips snap to ledges"""
    c.save(); c.translate(x,y); c.scale(s,s); ph=y/ (FH*.5)
    def grip(o,b):
        q=(y/s*0+ph*1.0+o); f=math.floor(q); k=ease((q-f)*2.2); return b+((f+1-k) - q +0.5)*0-((k if k<1 else 0)*0)+ (q-f-.5)*90*(1 if k>=1 else -1)*0.9
    g=[math.sin(ph*pi+o)*70 for o in(0,pi,pi*.9,-.1)]
    sk=PALE
    for sx,gg,yy,el in((-1,g[0],-330,-120),(1,g[1],-330,-120)):
        hx=sx*190; hy=yy+gg; limb(c,[(sx*70,-60),(sx*255,-70+gg*.4),(hx,hy)],46,26,sk,9); hand(c,hx,hy-14,.62,sx*.1,fl=1.75,spread=.3,skin=sk,mir=-sx,ink=10)
    for sx,gg in((-1,g[2]),(1,g[3])):
        limb(c,[(sx*60,250),(sx*290,190+gg*.5),(sx*200,470+gg)],56,28,sk,9); hand(c,sx*200,490+gg,.5,pi+sx*.5,fl=1.3,skin=sk,mir=sx,ink=10)
    Q=shape(c,[(-110,-90),(0,-120),(110,-90),(100,80),(135,300),(90,390),(50,330),(10,420),(-40,335),(-95,400),(-130,290),(-100,80)],(.62,.64,.56),10)
    with clip(c,Q): poly(c,[(30,-120),(60,100),(20,430),(300,430),(300,-120)],(.12,.20,.25),.6); hatch(c,-20,60,90,400,16,-.9,6,INK,.6,ln=120)
    r=np.random.RandomState(4); poly(c,[(-90,-150),(0,-245),(90,-150),(105,0),(70,190),(0,240),(-70,190),(-105,0)],INK)
    for i in range(16):
        x0=r.uniform(-90,90); brush(c,[(x0*.6,-210),(x0*1.1,-20),(x0*1.15+math.sin(t*3+i)*16,r.uniform(160,330))],r.uniform(12,26),INK if i%3 else (.20,.30,.34))
    c.restore()
def tower(c,t,lady=None,wave=True,dark=0):
    top=-10*FH; X0,X1=170,910
    c.rectangle(-1500,top-3000,4200,9*FH+3000+800); fill(c,lin(0,top-600,0,200,(0,(.02,.07,.10)),(.6,(.07,.22,.25)),(1,(.22,.38,.34))))
    ell(c,980,top+120,700,700,rad(980,top+120,700,(0,(1,.95,.6,.5)),(1,(1,.95,.6,0)))); ell(c,980,top+120,150,150,(.97,.92,.68)); ell(c,940,top+150,28,24,(.8,.74,.5)); ell(c,1030,top+80,20,18,(.8,.74,.5))
    r=np.random.RandomState(11)
    for i in range(9): ell(c,-400+((i*270+t*30)%2100),top-100+r.uniform(0,900),r.uniform(200,380),r.uniform(24,44),(.05,.15,.18),.75)
    for i in range(14):
        x=-900+i*210; h=r.uniform(700,2300); c.rectangle(x,-h,190,h+200); fill(c,mix((.03,.09,.11),(.06,.16,.18),r.rand()))
        for k in range(int(h/110)):
            for q in range(3):
                if r.rand()<.2: c.rectangle(x+24+q*55,-h+40+k*110,26,40); fill(c,(.90,.70,.30),.6)
    Q=shape(c,[(X0,top+130),(X1,top+130),(X1+6,40),(X0-6,40)],(.21,.31,.31),16,sp=False)
    with clip(c,Q):
        c.rectangle(X0-20,top,250,5000); fill(c,lin(X0,0,X0+260,0,(0,(.02,.05,.08,.75)),(1,(.02,.05,.08,0))))
        for i in range(70):
            x,y=r.uniform(X0,X1),r.uniform(top+100,0); brush(c,[(x,y),(x+r.uniform(-30,30),y+50),(x+r.uniform(-40,40),y+r.uniform(80,170))],7,INK,.5)
            if i%2: 
                for q in range(2): shape(c,[(x+q*14,y+q*26),(x+46+q*14,y+q*26),(x+46+q*14,y+20+q*26),(x+q*14,y+20+q*26)],(.33,.27,.24),4,sp=False)
    shape(c,[(X0-40,top+100),(X1+40,top+100),(X1+40,top+150),(X0-40,top+150)],(.28,.38,.37),14,sp=False)
    shape(c,[(300,top-40),(420,top-40),(420,top+96),(300,top+96)],(.18,.25,.26),12,sp=False); brush(c,[(640,top+96),(642,top-60),(640,top-220)],10); brush(c,[(590,top-180),(640,top-170),(700,top-184)],7)
    for f in range(1,10):
        y=-f*FH
        for k,xc in enumerate((300,540,780)):
            hot=f==9 and k==1
            lit_=hot or (r.rand()<.12)
            w,h=150,200
            shape(c,[(xc-w/2-14,y+40),(xc+w/2+14,y+40),(xc+w/2+14,y+h+54),(xc-w/2-14,y+h+54)],(.15,.20,.21),9,sp=False,wb=1)
            c.save(); c.rectangle(xc-w/2,y+52,w,h-6); c.clip(); c.rectangle(xc-w/2,y+52,w,h)
            fill(c,lin(0,y+52,0,y+h+50,(0,(1,.84,.42)),(1,(.90,.52,.20))) if hot else ((.62,.42,.20) if lit_ else (.04,.09,.11)))
            if hot and wave:
                a=math.sin(t*5.2)*.45; ink=(.09,.05,.06); ell(c,xc,y+162,34,36,ink)
                for q in range(7): ell(c,xc-34+q*11.5,y+140-14*math.sin(q/6*pi),13,13,ink)
                poly(c,[(xc-50,y+270),(xc-44,y+212),(xc,y+192),(xc+44,y+212),(xc+50,y+270)],ink); limb(c,[(xc+34,y+222),(xc+58,y+190),(xc+54+a*26,y+138)],16,10,ink,0); hand(c,xc+54+a*30,y+126,.2,a,flat=ink)
            elif not hot: poly(c,[(xc-70,y+60),(xc-20,y+60),(xc-60,y+190),(xc-75,y+190)],(.6,.8,.75),.16,sp=False)
            c.restore(); brush(c,[(xc,y+52),(xc,y+150),(xc,y+h+48)],9,t0=1,t1=1) if not hot else None
            shape(c,[(xc-w/2-26,y+h+50),(xc+w/2+26,y+h+50),(xc+w/2+26,y+h+74),(xc-w/2-26,y+h+74)],(.36,.45,.42),8,sp=False,wb=1)
            if hot: ell(c,xc,y+150,330,330,rad(xc,y+150,330,(0,(1,.75,.3,.42)),(1,(1,.75,.3,0))))
        c.select_font_face('Anton'); c.set_font_size(64); c.move_to(X1-58,y+180); c.text_path(str(f)); fill(c,(.72,.76,.66),.55 if f<9 else .95)
    c.rectangle(-1500,30,4200,2500); fill(c,(.05,.09,.10)); brush(c,[(-1500,34),(540,28),(2700,34)],16,t0=1,t1=1)
    shape(c,[(470,-170),(610,-170),(610,36),(470,36)],(.30,.17,.14),10,sp=False); limb(c,[(60,40),(62,-200),(60,-430),(0,-470)],20,14,(.1,.14,.15),5)
    ell(c,-10,-450,260,260,rad(-10,-450,260,(0,(1,.85,.45,.7)),(1,(1,.85,.45,0))))
    if lady is not None: lady_climb(c,540,lady,t,.82)
def s_tower(c,t,u,d):
    k=ease((u-.06)/.8); z=math.exp(lerp(math.log(2.5),math.log(.56),k)); y=lerp(-9*FH+150,-1500,ease(k*1.05) if k<.95 else 1)
    cam(c,z,540,y,t,3); tower(c,t); rain(c,t)
def s_climb(c,t,u,d):
    # five jerky climbs
    n=5; q=u*n*1.02; f=min(math.floor(q),n); st=f+ease((q-f)*2.4); fy=lerp(-3.0*FH,-7.55*FH,st/n)
    cy=lerp(-3.0*FH-80,-7.9*FH,ease(u*1.05)); cam(c,lerp(1.0,1.2,u),540,cy,t,5); tower(c,t,lady=fy+120); rain(c,t)
def s_boy(c,t,u,d):
    cam(c,1.0+.13*ease(u),540,800,t,3); room(c,(.16,.29,.29))
    window(c,-330,120,480,800,t); ell(c,150,700,900,900,rad(150,700,900,(0,(.8,.8,.4,.25)),(1,(.8,.8,.4,0))))
    sm=ease((u-.36)/.16); bl=max(0,1-abs(t%2.3-1.2)/.09)
    torso(c,560,1190,1.15,'kid',330); lk=ease((u-.52)/.12)
    face(c,'kid',560,800,1.32,.03*math.sin(t),look=(-.75*lk,.0),pr=25,blink=bl,mouth='smile' if sm>.02 else 'flat',mo=sm,brow=.3*sm,t=t)
    full(c,rad(100,600,1200,(0,(.35,.36,.12,.35)),(1,(0,0,0,0))),SCR)
PR=[(250,430,1.7,-.25,0),(760,350,1.8,.2,.12),(520,700,1.9,.02,.24),(240,1010,1.75,-.4,.36),(830,860,1.7,.35,.46),(610,1190,1.8,-.1,.56),(860,1270,1.5,.5,.64)]
def glass(c,t,app,smear=0):
    c.rectangle(-300,-300,W+600,H+600); fill(c,lin(0,0,0,H,(0,(.36,.46,.47)),(.55,(.72,.70,.52)),(1,(.52,.48,.38))))
    r=np.random.RandomState(21)
    for i in range(12):
        x=-200+i*125; h=r.uniform(500,1200); c.rectangle(x,H-h,110,h+300); fill(c,(.28,.36,.36),.45)
    c.rectangle(-300,-300,W+600,H+600); fill(c,(.80,.86,.80),.30)
    for i in range(60):
        x,y=r.uniform(-50,W+50),r.uniform(0,H); l=r.uniform(20,150); brush(c,[(x,y),(x+3,y+l*.5),(x,y+l)],7,(.93,.97,.92),.5); ell(c,x,y+l,6,8,(.95,1,.95),.7)
    for i,(x,y,s,ro,a) in enumerate(PR):
        k=cl((app-a)/.05)
        if k<=0: continue
        c.push_group(); s2=s*(1.12-.12*k)
        hand(c,x,y,s2,ro,fl=1.95,spread=.27,mir=1 if i%2 else -1,flat=(.06,.13,.16))
        for q in range(3):
            xx=x-50+q*46; L=(60+40*q)*(1+.4*math.sin(i+q)); brush(c,[(xx,y+60*s),(xx+4,y+60*s+L*.6),(xx,y+60*s+L)],13,(.06,.13,.16),t0=.7)
        c.pop_group_to_source(); 
        if smear and i==2: k*=1-.55*smear
        c.paint_with_alpha(.80*k)
    if smear:
        for q in range(9):
            y=520+q*36; brush(c,[(300,y+30),(520,y-10+8*math.sin(q)),(300+470*min(1,smear*1.3),y+22)],40,(.13,.22,.24) if q%2 else (.80,.84,.74),.42)
    for x in(-36,W+36): limb(c,[(x,-300),(x,900),(x,H+300)],120,120,(.25,.18,.15),12)
    limb(c,[(-300,-8),(540,-8),(W+300,-8)],130,130,(.25,.18,.15),12)
def s_prints(c,t,u,d):
    cam(c,1.18-.12*ease(u),540,840,t,3); glass(c,t,cl((u-.52)*1.75) if u>.5 else 0)
    if u<.5:
        # his shadowed reflection leaning in
        c.push_group(); face(c,'teen',540,870,1.25,0,look=(math.sin(t*1.5)*.5,-.1),pr=24,mouth='flat',t=t); torso(c,540,1330,1.25,'teen',330); c.pop_group_to_source(); c.paint_with_alpha(.62*(1-ease((u-.42)/.08)))
def s_wipe(c,t,u,d):
    cam(c,1.12+.12*ease(u),540,780,t,4); sm=ease(u*1.5); glass(c,t,9,sm)
    k=math.sin(u*pi*5); hx=540+150*k; hy=720+40*math.cos(u*pi*10)+ (1-ease(u*5))*700
    limb(c,[(1120,1750),(900,1330),(hx+70,hy+210)],250,170,(.20,.42,.44),12)
    for q in range(3): brush(c,[(850+q*50,1420-q*60),(920+q*50,1440-q*50),(980+q*40,1400-q*50)],10)
    hand(c,hx,hy,2.05,-.45,skin=(.84,.62,.47),spread=.16,ink=6)
    shape(c,[(hx-190,hy-150),(hx-60,hy-190),(hx+110,hy-140),(hx+150,hy-10),(hx+60,hy+70),(hx-120,hy+50),(hx-210,hy-30)],(.85,.80,.64),10)
    for a in((-120,-90),(-20,-110),(60,-60)): brush(c,[(hx+a[0],hy+a[1]),(hx+a[0]+30,hy+a[1]+50),(hx+a[0]+10,hy+a[1]+110)],9,INK,.7)
def s_shock(c,t,u,d):
    z=1.0+.10*ease(u)+.22*ease((u-.30)/.08); cam(c,z,540,800,t,4+10*max(0,1-abs(u-.36)/.12)); room(c,(.12,.23,.27))
    fl=max(0,1-abs(u-.36)/.07)+.6*max(0,1-abs(u-.50)/.04)
    r=np.random.RandomState(int(t*8))
    if u>.33:
        for i in range(46):
            a=i/46*2*pi+r.uniform(-.05,.05); R=r.uniform(620,800); brush(c,[(540+math.cos(a)*1500,800+math.sin(a)*1500),(540+math.cos(a)*1000,800+math.sin(a)*1000),(540+math.cos(a)*R,800+math.sin(a)*R)],36,INK,.8,t0=1)
    torso(c,540,1270,1.2,'teen',330); o=ease((u-.32)/.05)
    face(c,'teen',540,780,1.34,.012*math.sin(t*31)*o,look=(0,0),pr=lerp(24,13,o),mouth='open' if o>.05 else 'worry',mo=o,brow=.4+.8*o,t=t,eyes=1+.32*o)
    for i,(x,y) in enumerate([(300,640),(790,600),(760,1050)]):
        yy=y+((t*60+i*40)%90); Q=shape(c,[(x,yy-26),(x+13,yy+6),(x,yy+20),(x-13,yy+6)],(.75,.9,.9),5)
    if fl>0: full(c,(.85,1,.95),SCR,min(1,fl)*.55)
def s_bed(c,t,u,d):
    dawn=ease((u-.30)/.40); cam(c,1.0+.08*ease(u),540,880,t,2); room(c,mix((.10,.21,.25),(.36,.30,.26),dawn))
    # clock
    shape(c,[(820+105*math.cos(a),300+105*math.sin(a)) for a in np.linspace(0,2*pi,13)[:-1]],(.86,.82,.66),11)
    for k in range(12): a=k*pi/6; ell(c,820+82*math.cos(a),300+82*math.sin(a),5,5,INK)
    h=-pi/2+2*pi*(2+4.2*ease(u/.72))/12; mm=h*12+pi*1.5
    brush(c,[(820,300),(820+26*math.cos(h),300+26*math.sin(h)),(820+52*math.cos(h),300+52*math.sin(h))],13,t0=.9); brush(c,[(820,300),(820+40*math.cos(mm),300+40*math.sin(mm)),(820+76*math.cos(mm),300+76*math.sin(mm))],8,t0=.9)
    window(c,-150,230,390,720,t,dawn)
    Q=shape(c,[(90,900),(300,660),(780,660),(990,900),(1000,1500),(80,1500)],(.34,.20,.15),12)
    with clip(c,Q):
        for x in range(160,1000,110): brush(c,[(x,640),(x+3,1000),(x,1500)],12)
    shape(c,[(120,1000),(330,900),(760,900),(960,1000),(980,1350),(100,1350)],(.78,.76,.62),10)
    bl=max(0,1-abs(t%2.7-1.0)/.09); dr=ease((u-.55)/.2)*.35
    face(c,'teen',400,890,.88,-.05,look=(-.85,-.05),pr=22,blink=max(bl,dr),mouth='worry',brow=.5,t=t)
    face(c,'kid',735,1040,.78,.09,look=(-.8 if u<.8 else lerp(-.8,.15,ease((u-.8)/.08)),0 if u<.8 else -.85*ease((u-.8)/.08)),pr=22,blink=max(0,1-abs(t%3.1-2)/.09),mouth='soft',t=t)
    Q=shape(c,[(-60,1300),(200,1215),(420,1250),(640,1290),(900,1240),(1140,1300),(1200,2200),(-100,2200)],mix((.17,.30,.38),(.42,.36,.38),dawn),13)
    with clip(c,Q):
        for i in range(7):
            for k in range(7): 
                x,y=-40+i*190+(k%2)*95,1370+k*120; poly(c,[(x,y-40),(x+40,y),(x,y+40),(x-40,y)],mix((.55,.50,.30),(.7,.5,.3),dawn),.5,sp=False)
        for q in((200,1240,260,1500,180,1900),(640,1310,600,1560,700,1900),(900,1260,960,1500,900,1900)): brush(c,[(q[0],q[1]),(q[2],q[3]),(q[4],q[5])],20,INK,.7)
        poly(c,[(700,1200),(800,1500),(700,2200),(1300,2200),(1300,1200)],INK,.4)
    for x,m in((330,1),(520,-1)): 
        for q in range(4): limb(c,[(x+q*32,1262),(x+q*32+3,1295),(x+q*32,1330)],32,28,(.84,.62,.47),6)
    full(c,rad(60,560,1100,(0,mix((.30,.36,.18),(.60,.36,.12),dawn)+(.55,)),(1,(0,0,0,0))),SCR)
def s_relief(c,t,u,d):
    cam(c,1.02+.06*ease(u),540,800,t,2.5); room(c,(.40,.34,.27)); window(c,620,140,620,860,t,1); curtain(c,560,-60,190,1250,t)
    torso(c,470,1270,1.2,'teen',330); face(c,'teen',470,790,1.3,.04+.02*math.sin(t),look=(lerp(.7,-.35,ease((u-.35)/.15)),lerp(0,.35,ease((u-.35)/.15))),pr=24,mouth='soft',brow=.25,lit=1,blink=max(0,1-abs(u-.36)/.045),t=t,shade=.5)
    full(c,rad(980,560,1200,(0,(.62,.38,.14,.6)),(1,(0,0,0,0))),SCR)
def s_lookup(c,t,u,d,wave=0,t0=0):
    k=ease((u-.62)/.12) if not wave else 1
    z=(1.0+.22*ease(u)) if not wave else 1.0
    cam(c,z,540,790,t,3); room(c,(.26,.25,.24)); window(c,-300,130,430,800,t,1-.55*(1 if wave else ease(u)))
    # shadow creeping across the wall above
    g=.55*k; poly(c,[(-300,-300),(1400,-300),(1400,300+80*math.sin(t)),(900,240),(540,330+30*math.sin(t*1.3)),(200,220),(-300,300)],INK,g)
    torso(c,540,1210,1.12,'kid',330); 
    bl=max(0,1-abs(u-.60)/.04) if not wave else 0
    face(c,'kid',540,810,1.3,-.03*k,look=(lerp(.25,0,k),lerp(.1,-.95,k)),pr=24,blink=bl,mouth='smile' if k>.5 or wave else 'flat',mo=wave or max(0,2*k-1)*.4,brow=.5*k,t=t)
    if wave:
        r=ease(u/.28); a=math.sin((t-t0)*7.5)*.35*r; y=lerp(2100,1190,r)
        limb(c,[(1000,y+720),(960,y+380),(890,y+120)],170,105,(.80,.60,.22),10)
        for q in range(4): brush(c,[(850+q*22,y+230+q*85),(905+q*24,y+215+q*85),(990+q*20,y+240+q*85)],30,(.40,.22,.16),pw=.2)
        hand(c,885+a*70,y+30,1.75,a,ink=6)
    full(c,(.45,.55,.70),MUL,.55*k)
def s_lady(c,t,u,d):
    tt=u*d; f=1.0
    # flicker: dark, flash, dark, then hold
    if tt<.28: f=.0
    elif tt<.40: f=1
    elif tt<.52: f=.05
    else: f=.9+.1*math.sin(tt*37)
    if .95<tt<1.02: f=.1
    push=ease(tt/3.2); cam(c,1.0+.26*push**1.5,540,860,t,5+8*push); c.rectangle(-900,-900,3000,4000); fill(c,(.15,.24,.26))
    for i in range(17):
        a=-1.2+i*.15; brush(c,[(540+math.sin(a)*150,-420),(540+math.sin(a)*1200,700),(540+math.sin(a)*3000,2500)],14,INK,.7,t0=.4,t1=1.6)
    r=np.random.RandomState(6)
    for i in range(30): x,y=r.uniform(-200,1300),r.uniform(-200,2000); brush(c,[(x,y),(x+r.uniform(-40,40),y+60),(x+r.uniform(-60,60),y+140)],8,INK,.6)
    ell(c,540,300,900,700,rad(540,300,900,(.2,(0,0,0,.75)),(1,(0,0,0,0))))
    sk=PALE
    for m in(-1,1): # folded legs behind
        limb(c,[(540+m*90,250),(540+m*470,60),(540+m*400,420)],90,54,mix(sk,INK,.45),12); hand(c,540+m*395,450,1.0,pi-m*.3,fl=1.5,skin=mix(sk,INK,.45),mir=m)
    Q=shape(c,[(330,120),(750,120),(800,420),(740,600),(540,650),(340,600),(280,420)],(.45,.48,.44),13)
    with clip(c,Q): hatch(c,280,100,800,650,20,-.9,9,INK,.7,ln=260); poly(c,[(560,100),(620,650),(900,650),(900,100)],INK,.5)
    limb(c,[(360,470),(60,330),(110,720)],100,58,sk,12); hand(c,112,770,1.25,pi+.15,fl=2.0,spread=.3,skin=sk,mir=-1)
    wv=math.sin(max(0,tt-.5)*6.2)*.42
    limb(c,[(720,470),(930,640),(985,1000)],100,66,sk,12)
    c.save(); lady_face(c,540,720,1.12,pi+.07*math.sin(tt*1.7),t,grin=.8+.35*ease((tt-.9)/.9),look=(0,-.2)); c.restore()
    limb(c,[(985,1000),(975,1130),(935,1140),(862+wv*20,1010)],66,54,sk,12); hand(c,855+wv*50,945,1.3,wv*.8,fl=1.9,spread=.26,skin=sk,mir=1,ink=9)
    full(c,rad(540,820,1250,(0,(1,.98,.85)),(.55,(.62,.75,.72)),(1,(.10,.16,.2))),MUL)
    if f<1: full(c,(.01,.015,.02),None,1-f)
F=dict(wave=s_wave,tower=s_tower,boy=s_boy,climb=s_climb,prints=s_prints,wipe=s_wipe,shock=s_shock,bed=s_bed,relief=s_relief,lookup=s_lookup,bwave=lambda c,t,u,d:s_lookup(c,t,u,d,1,0),lady=s_lady)
