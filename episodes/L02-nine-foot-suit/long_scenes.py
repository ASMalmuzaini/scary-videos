from tailor import *
import json,re
D_=os.path.dirname(os.path.abspath(__file__)); _t=json.load(open(D_+'/tl.json')); _T={q[0]:q for q in _t['T']}; _i=[q[0] for q in _t['T']]
def at(id_,word,n=0):
    """seconds into the line when a word starts"""
    k=_i.index(id_); L=[w for w in _t['caps'] if w[3]==k and re.sub(r'\W','',w[2]).lower()==word]; return L[n][0]-_T[id_][1]
def said(id_): return _T[id_][3]-_T[id_][1]
warm=lambda c,a=.35: glow(c,1500,560,1100,(.55,.34,.14),a)
def nite(c,a=.4): full(c,(.40,.50,.78),MUL,a)
def talkm(id_,s): return s<said(id_)-.1 and math.sin(s*17)>-.1
def sit(c,t,look=(0,0),mouth='flat',x=1300,y=335,s=.42,suit=0,**k): return lambda: (bust(c,x,y,s,'suit' if suit else 'vest',not suit),toby(c,x,y,s,t,look=look,mouth=mouth,**k))
def backdrop(c,t,x=1250,z=1.8,a=.45,**k):
    c.save(); CA(c,z,x,450,t); shop(c,t,counter=0,**k); c.restore(); full(c,(.04,.03,.06),None,a)
def close(c,t,u,x=960,y=440,s=1.02,z0=1.,z1=1.08,bgx=1250,mul=.25,suit=0,tape=1,who='toby',bg={},w=.4,**k):
    backdrop(c,t,bgx,**bg); CA(c,lerp(z0,z1,ease(u)),960,520,t)
    if who=='toby': bust(c,x,y,s,'suit' if suit else 'vest',tape); toby(c,x,y,s,t,**k)
    elif who=='nell': bust(c,x,y,s,'apron',0); nell(c,x,y,s,t,**k)
    elif who=='crewe': bust(c,x,y,s,'crewe'); crewe(c,x,y,s,t,**k)
    warm(c,w); nite(c,mul)
def title(c,t,a,l1,l2,y=470):
    """a = seconds since it appeared"""
    k=ease(a/.25); c.save(); c.translate(960,y); z=1.12-.12*k+.015*a; c.scale(z,z); txt(c,l1,0,-110,130,(1,1,.95),edge=22,rot=-.02); txt(c,l2,0,70,200,(1,.36,.26),edge=26,rot=-.02); c.restore()
# ---- opening
def s_hook(c,t,u,d): # the camera climbs a suit that does not end
    y=lerp(1750,330,ease(u*1.05)); CA(c,1.05,960,y,t); wallp(c,2600); boards(c,2230,3000); [brush(c,[(1420,2230-i*213),(1445,2230-i*213),(1470,2230-i*213)],9,TAPE,t0=1,t1=1) for i in range(0,10)]; [txt(c,f"{i} FT",1540,2230-i*213,58,TAPE,FELL) for i in range(1,10)]; tapeline(c,[(1410,2230),(1412,1200),(1410,250)],40)
    suit_hang(c,960,290,1.85,1040,560,t); glow(c,300,500,1300,(.55,.34,.14),.5); nite(c,.22)
def s_fits(c,t,u,d):
    s=u*d; b=at('fits','perfectly')+1.05
    if s<b:
        backdrop(c,t,560,1.7,.35,sky='spring',snow=0); CA(c,1.0+.05*u,960,560,t); bust(c,960,-60,1.5,'suit',0); toby(c,960,-60,1.5,t,mouth='soft',seam=0,blink=0)
        for m in(-1,1): limb(c,[(960+m*700,1300),(960+m*520,990),(960+m*(190-20*ease(s/1.2)),800)],190,140,CLO,12); brush(c,[(960+m*178,762),(960+m*200,796),(960+m*190,836)],50,SHIRT,t0=.8,t1=.8); fist(c,960+m*(104-20*ease(s/1.2)),742,1.15,-m*1.0,m)
        warm(c,.4)
    else: rect(c,0,0,W,H,(.05,.03,.05)); c.save(); c.translate(960,560); c.scale(1.5,1.5); c.translate(-960,-560); glow(c,960,420,900,(.45,.10,.10),.4); c.restore(); title(c,t,s-b,'THE NINE-FOOT','SUIT')
def s_street(c,t,u,d):
    s=u*d; b=at('street','bell')-.3
    if s<b: CA(c,1.0+.16*ease(u*1.2),900,560,t); street(c,t,'night',0,lambda: form(c,720,1000,.42,t))
    else: CA(c,2.6+.2*(s-b),1128,600,t); street(c,t,'night',0,lambda: form(c,720,1000,.42,t),bell=.35*math.sin(t*9)*math.exp(-(s-b-.3)*.7))
def s_name(c,t,u,d): 
    s=u*d; b=at('name',"thats")-.15
    if s<b: CA(c,2.0+.15*u,860,500,t); street(c,t,'night',0,lambda: form(c,720,1000,.42,t))
    else: CA(c,1.5+.12*u,1240,440,t); shop(c,t,snow=0,person=sit(c,t,(-.1,0),'soft')); warm(c)
def s_work(c,t,u,d):
    s=u*d; n=0 if s<at('work','school')-.1 else 1 if s<at('work','and')-.1 else 2; CA(c,1.0+.05*u,960,540,t); K=[('spring',(.90,.90,.94)),('day',(.24,.38,.30)),('night',CLO)][n]; backdrop(c,t,660,1.6,.3,sky=K[0],snow=n==2); CA(c,1,960,540,t)
    if n==0: [suit_hang(c,500+q*460,170,.92 if q!=1 else 1.0,900,480,t+q,col=(.88,.86,.80) if q==1 else (.40,.44,.54)) for q in(0,1,2)]; r=np.random.RandomState(3); [ell(c,r.uniform(0,1900),((r.rand()+t*.07)%1)*1100,9,6,(1,.80,.84),.9,rot=t+i) for i in range(36)]
    elif n==1: [suit_hang(c,420+q*360,260,.62,820,430,t+q,col=(.22,.34,.30) if q%2 else (.36,.18,.18)) for q in range(4)]; r=np.random.RandomState(3); [poly(c,[(x-16,y),(x,y-9),(x+16,y),(x,y+9)],(.84,.46,.16)) for x,y in[(r.uniform(0,1900)+30*math.sin(t+i),((r.rand()+t*.08)%1)*1100) for i in range(22)]]
    else: [suit_hang(c,460+q*500,190,.92,940,500,t+q) for q in range(3)]; snowfall(c,t,60); nite(c,.4)
def s_crewe(c,t,u,d):
    s=u*d; a=at('crewe','how')-.2; b=at('crewe','how',1)-.2
    if s<a: close(c,t,u,who='crewe',mouth='flat',look=(.1,0),bgx=1150)
    elif s<b: # silk
        CA(c,1.05+.05*u,960,600,t); tabletop(c,t); x=lerp(760,1180,ease((s-a)/(b-a))); Q=shape(c,[(150,600),(600,560),(1100,600),(1780,560),(1800,860),(1200,900),(600,850),(160,900)],(.64,.16,.24),11)
        with clip(c,Q): [brush(c,[(200+i*200,560),(280+i*200,700),(220+i*200,900)],26,(.86,.36,.40),.55) for i in range(8)]; poly(c,[(140,720),(x,735),(140,752)],(.28,.15,.10),sp=False)
        shears(c,x+60,744,.9,-pi/2+pi,.10+.09*abs(math.sin(t*3.2))) if 0 else None
        c.save(); c.translate(x-250,744); shears(c,0,0,.82,pi/2,.09+.10*abs(math.sin(t*3.0))); c.restore(); fist(c,x-420,770,1.25,pi/2); limb(c,[(x-480,780),(x-760,860),(x-1200,1000)],130,170,SHIRT,10); glow(c,1500,200,1100,(.6,.4,.18),.45)
    else: # threading a needle in the dark
        rect(c,0,0,W,H,(.05,.05,.11)); glow(c,960,420,760,(.24,.30,.50),.8); CA(c,1.0+.06*u,960,540,t); k=ease((s-b)/(d-b)*1.2); needle(c,1130,500,1.0,0); thr(c,lerp(900,1190,k),500+10*math.sin(t*5)*(1-k),t); X_=lerp(900,1190,k)-150; Y_=480+10*math.sin(t*5)*(1-k)+12; pinch(c,X_,Y_,1.25,pi-.25,-1); limb(c,[(X_-380,Y_+80),(X_-620,Y_+240),(X_-900,Y_+560)],130,170,SHIRT,10); pinch(c,1134,790,1.25,.55); limb(c,[(1434,1010),(1560,1140),(1700,1400)],130,170,SHIRT,10); nite(c,.45)
def needle(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); Q=shape(c,[(-13,-70),(0,-90),(13,-70),(14,-10),(7,120),(0,340),(-7,120),(-14,-10)],(.80,.86,.90),8); ell(c,0,-38,5.5,24,INK); brush(c,[(-5,-10),(-3,120),(-1,300)],4,(1,1,1),.9); c.restore()
def thr(c,x,y,t,col=(.86,.16,.14)): brush(c,[(x-800,y+260),(x-420,y+120+10*math.sin(t*2)),(x-160,y-10),(x,y-38)],9,INK,t0=.9,t1=.8); brush(c,[(x-800,y+260),(x-420,y+120+10*math.sin(t*2)),(x-160,y-10),(x,y-38)],5,col,t0=.9,t1=.8)
def s_rule(c,t,u,d): CA(c,1.25+.1*ease(u),1260,470,t); shop(c,t,sky='day',snow=0,person=lambda:(bust(c,1120,300,.44,'crewe'),crewe(c,1120,300,.44,t,rot=.06,look=(.7,.1)),bust(c,1440,350,.38),toby(c,1440,350,.38,t,look=(-.7,-.2),mouth='open' if math.sin(t*12)>.1 else 'soft',mo=-.5))); glow(c,300,200,1300,(.6,.55,.45),.4)
def sampler(c,t,k,y=490):
    """the rule, embroidered and framed"""
    shape(c,[(330,110),(1590,110),(1590,870),(330,870)],OCH,15,sp=False); shape(c,[(376,156),(1544,156),(1544,824),(376,824)],(.90,.86,.74),10,sp=False); dash(c,[(410,190),(960,186),(1510,190)],46,8,(.70,.16,.14)); dash(c,[(410,790),(960,794),(1510,790)],46,8,(.70,.16,.14)); dash(c,[(408,190),(404,490),(408,790)],24,8,(.70,.16,.14)); dash(c,[(1512,190),(1516,490),(1512,790)],24,8,(.70,.16,.14))
    L=['A Tailor Never','Writes Down','His Own Measure']; c.select_font_face(FELL); n=int(sum(map(len,L))*cl(k)+.5)
    for i,l in enumerate(L):
        c.set_font_size(146 if i<2 else 138); w=c.text_extents(l)[4]; c.move_to(960-w/2,370+i*165); c.text_path(l[:max(0,n)]); c.set_source_rgb(*((.10,.09,.14) if i<2 else (.66,.12,.12))); c.fill(); n-=len(l)
def s_rule2(c,t,u,d): CA(c,1.0+.07*u,960,500,t); wallp(c,1400); sampler(c,t,u*d/said('rule2')); glow(c,1500,100,1100,(.6,.4,.18),.45)
def s_why(c,t,u,d):
    s=u*d; b=at('why','because')-.25
    if s<b: close(c,t,u,mouth='open' if s<at('why','why')+.3 and math.sin(s*15)>0 else 'soft',mo=-.6,look=(-.5,-.1),bgx=1100,bg=dict(sky='day',snow=0))
    else: close(c,t,u,who='crewe',s=1.16,y=460,bg=dict(sky='day',snow=0),mouth='flat',look=(.75*math.sin((s-b)*1.1),0),z1=1.14,bgx=1150,mul=.45,blink=.18)
def s_died(c,t,u,d):
    s=u*d; b=at('died','one')-.2
    if s<at('died','he')-.15: CA(c,1.15+.06*u,1300,500,t); shop(c,t,person=lambda:(c.save(),shape(c,[(1210,700),(1200,330),(1290,280),(1380,330),(1370,700)],(.34,.15,.12),11),c.restore(),shape(c,[(1236,660),(1230,360),(1290,330),(1350,360),(1344,660)],(.50,.16,.18),8),tapeline(c,[(1250,330),(1290,300),(1340,340),(1350,560)],20)),lampon=0); nite(c,.5)
    elif s<b: CA(c,1.1+.05*u,960,600,t); tabletop(c,t); shears(c,1000,700,1.35,.9,.16); keyshape(c,420,520,1.6,BR,.5); olamp(c,1560,640,1.9,1,t); glow(c,1500,300,1000,(.6,.4,.18),.4)
    else: CA(c,1.0+.12*ease((s-b)/(d-b)),960,540,t); drawer(c,t,0); nite(c,.3)
def drawer(c,t,op=0,inside=None,pry=0):
    rect(c,-300,-300,2600,1800,(.44,.25,.15)); [brush(c,[(-300,40+i*130),(900+60*(i%3),46+i*130),(2200,38+i*130)],7,(.28,.14,.09),.8) for i in range(10)]; shape(c,[(-300,-300),(2300,-300),(2300,150),(-300,150)],(.60,.37,.20),13,sp=False)
    if op: 
        quad(c,[(360,300),(1560,300),(1560,820),(360,820)],(.06,.03,.04),12); 
        if inside: inside()
    y=330+op*330; shape(c,[(330,y-30),(1590,y-30),(1590,y+430),(330,y+430)],(.50,.29,.17),14,sp=False); shape(c,[(390,y+30),(1530,y+30),(1530,y+370),(390,y+370)],(.42,.23,.14),9,sp=False); ell(c,960,y+200,62,76,INK); ell(c,960,y+200,50,64,OCH); ell(c,960,y+184,13,15,INK); poly(c,[(952,y+184),(968,y+184),(976,y+232),(944,y+232)],INK,sp=False)
    if pry: c.save(); c.translate(1120+6*math.sin(t*26)*pry,y-20); shears(c,0,-20,1.0,pi+.5,.02); fist(c,-100,-215,1.25,pi-.2); limb(c,[(-110,-330),(-60,-560),(60,-900)],130,170,SHIRT,10); c.restore()
    warm(c,.3)
# ---- letters
def doorfloor(c,t,env=0,gap=1,col=(.52,.66,.86)):
    """floor level: the bottom of the door, the gap and the boards"""
    rect(c,-600,-500,3600,1100,mix(AUB,INK,.2)); shape(c,[(-600,-500),(-90,-500),(-90,560),(-600,560)],mix(WOOD,INK,.3),11,sp=False); shape(c,[(980,360),(3000,360),(3000,560),(980,560)],mix(WOOD,INK,.35),11,sp=False); shape(c,[(-80,-500),(0,-500),(0,560),(-80,560)],mix(WOOD,INK,.1),11,sp=False); shape(c,[(900,-500),(980,-500),(980,560),(900,560)],mix(WOOD,INK,.1),11,sp=False)
    quad(c,[(0,-500),(900,-500),(900,520),(0,520)],(.26,.34,.30),11); quad(c,[(120,-500),(780,-500),(780,400),(120,400)],(.20,.27,.25),9); quad(c,[(0,516),(900,516),(900,562),(0,562)],col if gap else (.03,.04,.06),8)
    Q=quad(c,[(-600,560),(3000,560),(3000,1700),(-600,1700)],(.32,.19,.14),11)
    with clip(c,Q):
        if gap: poly(c,[(0,560),(900,560),(1120,860),(-180,860)],col,.20,sp=False)
        for j in range(6): y=600+j**1.35*74; brush(c,[(-600,y),(900,y+3),(3000,y)],9,INK,.7,t0=1,t1=1)
        r=np.random.RandomState(9)
        for i in range(30): X=r.uniform(-500,2800); Y=590+r.rand()*500; brush(c,[(X,Y),(X+70,Y+3),(X+r.uniform(90,240),Y)],6,(.20,.11,.09),.8)
def env(c,x,y,rot=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*.62); shape(c,[(-170,-110),(170,-110),(170,110),(-170,110)],(.86,.82,.70),10,sp=False); brush(c,[(-165,-104),(0,24),(165,-104)],8,INK,.8,t0=1,t1=1); ell(c,0,20,30,36,INK); ell(c,0,20,22,27,(.10,.10,.14)); c.restore()
def s_under(c,t,u,d):
    s=u*d; b=at('under','somebody')-.3
    if s<b: CA(c,1.35+.2*ease(u),330,640,t); shop(c,t,sky='day',snow=0,front_=lambda: env(c,300,940,.1,.42)); glow(c,300,300,900,(.6,.6,.55),.35)
    else: k=ease((s-b-.35)/.9); CA(c,1.1,560,560,t); doorfloor(c,t); c.save(); c.rectangle(-300,545,3000,900); c.clip(); env(c,430,470+250*k,.06,1.5); c.restore(); nite(c,.4)
def lhold(c,t,u): CA(c,1.0+.07*u,960,540,t); tabletop(c,t,120); glow(c,1600,100,1100,(.7,.46,.2),.55)
def thumbs(c,e=560):
    for m in(-1,1):
        X=960+m*e; limb(c,[(X+m*420,1350),(X+m*260,1060),(X+m*120,880)],170,140,SHIRT,10); shape(c,[(X+m*14,690),(X+m*80,650),(X+m*170,690),(X+m*186,800),(X+m*130,880),(X+m*40,860),(X+m*8,780)],SKN,10); limb(c,[(X+m*90,800),(X+m*30,730),(X-m*44,690)],58,44,SKN,9); ell(c,X-m*46,682,15,11,(.95,.80,.70)); brush(c,[(X+m*120,700),(X+m*150,760),(X+m*130,830)],7,SKD,.6)
def s_order(c,t,u,d): lhold(c,t,u); letter(c,t,['One black suit.','Wool.  Three buttons.','','Measurements:'],u*d/said('order')*1.05,y=520,h=880,size=130); thumbs(c)
def measure(c,t,u,d,id_,rows,z=1.0,tp=0): # big chalk number over the letter
    lhold(c,t,u); CA(c,z,960,540,t); letter(c,t,rows,u*d/said(id_)*1.1,y=500,h=800,size=170,lh=190,y0=330); thumbs(c)
def s_nine(c,t,u,d): measure(c,t,u,d,'nine',['Height:','9 feet, 1 inch'])
def s_arms(c,t,u,d): 
    s=u*d; b=at('arms','eleven')+.75
    if s<b: measure(c,t,u,d,'arms',['Arms:  58 inches','Neck:  11'])
    else: close(c,t,u,mouth='flat',brow=.4,look=(0,.5),z0=1.02,mul=.2)
def s_coins(c,t,u,d):
    s=u*d; b=at('coins','but')-.15
    if s<b: close(c,t,u,mouth='smile' if s<at('coins','joke') else 'soft',mo=.2,look=(.2,.35),bgx=1100)
    else:
        CA(c,1.05+.08*u,960,620,t); tabletop(c,t); env(c,560,600,-.25,2.0); r=np.random.RandomState(5)
        for i in range(11):
            k=ease((s-b-.5-i*.11)/.3); 
            if k>0: x=1000+r.uniform(-190,500); y=lerp(300,620+r.uniform(-60,210),k); ell(c,x,y+6,66,50,INK); ell(c,x,y,58,42,(.16,.17,.19)); ell(c,x,y,44,30,(.25,.27,.28)); brush(c,[(x-20,y-4),(x,y+10),(x+22,y-8)],6,INK); brush(c,[(x-46,y-12),(x-20,y-32),(x+14,y-36)],6,(.55,.66,.66),.8); ell(c,x+r.uniform(-50,50),y+40,26,9,(.24,.14,.08),.9)
            else: r.uniform(0,1);r.uniform(0,1);r.uniform(0,1)
        glow(c,1500,100,1100,(.6,.4,.18),.45)
def s_sew(c,t,u,d):
    s=u*d; b=at('sew','i',1)-.2
    if s<b: n=min(6,1+int(6*s/b)); CA(c,1.05+.1*u,960,560,t); tabletop(c,t); stitch(c,t,s); txt(c,f'NIGHT {n}',1560,190,96,TAPE,FELL,edge=14); glow(c,1400,200,1100,(.6,.4,.18),.45)
    else:
        CA(c,.92+.06*ease(u),960,500,t); wallp(c,960); boards(c,950); suit_hang(c,1020,10,1.0,930,520,t,sw=.4); X=640
        for m in(-1,1): limb(c,[(X+m*54,120),(X+m*80,560),(X+m*110,1010)],26,26,WOOD,9)
        for q in range(8): brush(c,[(X-62-q*6,190+q*104),(X,193+q*104),(X+62+q*6,190+q*104)],30,INK,t0=1,t1=1,pw=.05); brush(c,[(X-58-q*6,189+q*104),(X,191+q*104),(X+58+q*6,189+q*104)],17,(.58,.36,.20),t0=1,t1=1,pw=.05)
        a=math.sin(t*4)*14; man(c,X,620,.50,t,lambda c,x,y,q:toby(c,x,y,q,t,look=(.8,.1),mouth='flat'),arms=(None,[(168,-930),(330,-980+a*.5),(470,-1120+a)])); olamp(c,1500,950,1.2,1,t); glow(c,1500,500,1100,(.6,.4,.18),.4); nite(c,.15)
def stitch(c,t,s,txt_=None):
    """a needle walks through black cloth"""
    Q=shape(c,[(-60,520),(500,470),(1100,510),(1990,470),(1990,1000),(1200,1040),(500,1000),(-60,1030)],CLO,12)
    with clip(c,Q):
        [brush(c,[(i*220-40,480),(i*220+40,720),(i*220,1020)],30,(.20,.22,.30),.6) for i in range(10)]; x=(s*210)%1500+220; dash(c,[(60,720),(x*.5,724),(x,718)],max(2,int(x/52)),13,(.86,.86,.84)); 
        if txt_: txt(c,txt_,960,880,120,(.60,.74,.95),FELL,a=.85)
    w=abs(math.sin(s*5)); needle(c,x+150,706-60*w,.72,-pi/2+.35*w); brush(c,[(x,718),(x+40,690-40*w),(x+125,690-50*w)],6,(.9,.9,.88),t0=1,t1=1); pinch(c,x+205,712-60*w,1.05,.12); limb(c,[(x+520,770-60*w),(x+700,900),(x+1100,1150)],130,170,SHIRT,10)
def winsuit(c,t,H_=1560): return lambda: suit_hang(c,660,216,.30,H_,1560,t,hook=0)
def s_window(c,t,u,d): CA(c,lerp(1.25,1.9,ease(u)),lerp(900,720,ease(u)),lerp(560,690,ease(u)),t); street(c,t,'night',0,lambda: (suit_hang(c,720,548,.27,1040,1010,t,hook=0,sw=.3)))
def s_gone(c,t,u,d):
    s=u*d; a=at('gone','the',1)-.15; b=at('gone','and')-.2
    if s<a: CA(c,1.7+.06*u,740,660,t); street(c,t,'day',0,lambda:(brush(c,[(660,600),(720,570),(780,600)],12,WOOD),brush(c,[(720,572),(722,552),(730,540)],7)),lit=0)
    elif s<b: CA(c,3.2,300,640,t); shop(c,t,sky='day',snow=0); shape(c,[(262,590),(322,590),(322,660),(262,660)],OCH,6,sp=False); ell(c,292,620,7,8,INK); brush(c,[(270,640),(292,642),(340,640)],10,INK,t0=1,t1=1)
    else: CA(c,1.15+.1*u,560,620,t); doorfloor(c,t,col=(.84,.88,.86)); env(c,470,720,.06,1.5)
def s_big1(c,t,u,d): lhold(c,t,u); letter(c,t,['Thank you.','It is a little','too big.'],u*d/said('big1')*1.05,y=500,h=800,size=170,lh=180,y0=330); thumbs(c); nite(c,.25)
def s_eight(c,t,u,d): measure(c,t,u,d,'eight',['Height:','8 feet, 4 inches'])
def s_nell(c,t,u,d): s=u*d; L=s>at('nell','she')-.1 if 0 else s>said('nell')-.9; CA(c,1.5+.1*ease(u),1260,430,t); shop(c,t,person=lambda:(bust(c,1440,310,.42,'apron',0),nell(c,1440,310+(5*math.sin(t*14) if L else 0),.42,t,rot=-.08,look=(-.6,.5),mouth='smile' if L else 'soft',mo=.3),bust(c,1230,350,.42),toby(c,1230,350,.42,t,look=(.1,.6),mouth='flat'),paper(c,1215,610,210,150,-.06))); warm(c)
def s_nell2(c,t,u,d): close(c,t,u,who='nell',mouth='smile' if talkm('nell2',u*d) or u*d>said('nell2') else 'soft',mo=.25,look=(-.35,0),bgx=1000,mul=.08)
def tag(c,x,y,s_,k=1): c.save(); c.translate(x,y); z=1.3-.3*k; c.scale(z,z); c.rotate(-.04); shape(c,[(-130,-46),(130,-46),(130,46),(-130,46)],(.90,.85,.70),9,sp=False); txt(c,s_,0,2,66,(.10,.09,.14),FELL); c.restore()
def s_shrinks(c,t,u,d):
    s=u*d; CA(c,1.0+.05*u,960,540,t); wallp(c,980); boards(c,960); T_=[0,at('shrinks','seven')-.2,at('shrinks','seven',1)-.2,at('shrinks','six')-.2]; HH=[1020,930,840,740]; LB=['8 FT 4','7 FT 9','7 FT 2','6 FT 8']
    brush(c,[(-100,60),(960,64),(2020,60)],22,OCH,t0=1,t1=1,pw=.05)
    for i in range(4):
        k=ease((s-T_[i])/.35)
        if k>0: X=330+i*420; suit_hang(c,X,lerp(-900,150,k),.68,HH[i],480-i*36,t+i); k2=ease((s-T_[i]-.3)/.2); k2>0 and tag(c,X,150+HH[i]*.68+50,LB[i],k2)
    warm(c,.35); nite(c,.15)
def s_same(c,t,u,d):
    s=u*d; CA(c,1.0+.10*ease(u),960,560,t); tabletop(c,t,100)
    for q in range(4): letter(c,t,['','','','','It is a little too big.'],1,x=760+q*120,y=470+q*30,rot=-.22+q*.07,w=1100,h=860,size=104,lh=120)
    k=(s-at('same','it')+.15)/1.6; letter(c,t,['','','','','It is a little too big.'],k,x=1000,y=560,rot=.0,w=1180,h=880,size=124,lh=130,y0=300); k>1 and brush(c,[(500,880),(900,868),(1420,884)],12,(.66,.12,.12),t0=.2); glow(c,1600,100,1100,(.6,.4,.18),.45)
def s_pride(c,t,u,d): s=u*d; close(c,t,u,mouth='worry' if s<at('pride',"im") else 'flat',brow=-.5 if s>at('pride',"im") else .3,look=(0,.3) if s<at('pride',"im") else (0,0),z1=1.14,mul=.2,rot=.02*math.sin(t*.8))
# ---- snow
def track(c,pts,sc=1,a=1,col=(.30,.42,.60)):
    for i,(x,y,L,r) in enumerate(pts): foot(c,x,y,L*sc,L*.30*sc,r,1 if i%2 else -1,col,a)
def s_snow(c,t,u,d):
    s=u*d; b=at('snow','and')-.1; k=ease((s-b)/1.4)
    P=[(1100-i*16+(26 if i%2 else -26)*(1+i*.16),935+i*i*4.0+i*26,64+i*17,.10) for i in range(6)]
    CA(c,lerp(1.0,1.5,k),lerp(900,1080,k),lerp(540,800,k),t); street(c,t,'day',1,lit=0,fall=0,prints_=lambda: track(c,P)); snowfall(c,t,110)
def snowground(c,t):
    rect(c,-600,-600,3200,2400,lin(0,0,0,1080,(0,(.60,.70,.82)),(1,(.84,.91,.96)))); r=np.random.RandomState(2)
    for i in range(18): x,y=r.uniform(-300,2100),r.uniform(-300,1300); brush(c,[(x,y),(x+110,y-14),(x+260,y+4)],11,(.50,.60,.76),.45)
def s_prints(c,t,u,d):
    s=u*d; b=at('prints','and',1)-.2 if len([1 for w in _t['caps'] if w[3]==_i.index('prints') and w[2]=='And']) else d*.5; b=at('prints','every')-.3
    if s<b: CA(c,1.1+.1*u,960,540,t); snowground(c,t); foot(c,760,520,820,210,.12,-1); foot(c,1240,500,780,200,.16,1)
    else: 
        k=(s-b)/(d-b); CA(c,1.0,lerp(700,1260,ease(k)),540,t); snowground(c,t); x=-100; P=[]
        for i in range(13): L=500*.87**i; P.append((x,540+(.26*L if i%2 else -.26*L),L,pi/2)); x+=L*.62
        track(c,P)
    snowfall(c,t,50)
def sidehouse(c,t,sky,P,win=1):
    rect(c,-600,-600,3200,1700,lin(0,-300,0,800,(0,(.56,.68,.76)),(1,(.84,.88,.88))) if sky=='day' else (.05,.08,.16)); shape(c,[(300,-300),(2600,-300),(2600,700),(300,700)],(.56,.27,.25),13,sp=False); r=np.random.RandomState(4)
    for i in range(60): x=r.uniform(330,2100); y=r.uniform(-200,660); brush(c,[(x,y),(x+34,y+1),(x+70,y)],9,(.38,.16,.17),.7)
    pane(c,960,20,230,290,0,'day',t); [drape(c,962+q*116,22,110,286,(.80,.74,.62),1-2*q) for q in(0,1)]; shape(c,[(920,330),(1080,308),(1240,330),(1230,352),(930,352)],SNOW,8); quad(c,[(-600,690),(2600,690),(2600,1700),(-600,1700)],SNOW,12); shape(c,[(-600,690),(330,690),(330,650),(-600,660)],SNOW,0); track(c,P); [brush(c,[(x,760+40*(i%3)),(x+120,750+40*(i%3)),(x+260,762+40*(i%3))],9,(.55,.65,.80),.5) for i,x in enumerate(range(-300,2200,310))]
def s_around(c,t,u,d):
    s=u*d; b=at('around','and')-.2; P=[(-60+i*118,930-i*16+(26 if i%2 else -26),150-i*6,1.25-.05*i) for i in range(9)]+[(1030,742,86,0),(1100,744,86,0)]
    k=ease(s/b); k2=ease((s-at('around','window')+.9)/1.2); CA(c,1.25+.15*k2,lerp(420,1070,k),lerp(lerp(700,720,k),330,k2),t); sidehouse(c,t,'day',P); snowfall(c,t,80); nite(c,.15+.2*k2)
# ---- the wait
def s_wait(c,t,u,d):
    s=u*d; a=at('wait','i',1)-.2; b=at('wait','and')-.3
    if s<a: k=s>at('wait','i')+2.0 if 0 else 0; CA(c,1.4,1280,430,t); shop(c,t,person=sit(c,t,(.5,.3),'flat'))
    elif s<at('wait','i',2)-.2: o=s<at('wait','lamp'); CA(c,1.7,1420,500,t); shop(c,t,lampon=o,person=sit(c,t,(.8,.3),'flat')); (nite(c,.1) if o else nite(c,.75))
    else: 
        CA(c,1.3+.12*ease((s-a)/(d-a)),520,660,t); shop(c,t,lampon=0,counter=0,front_=lambda: sitting(c,500,860,.62,t)); nite(c,.68); glow(c,200,420,800,(.20,.28,.46),.5)
def sitting(c,x,y,s,t,look=(-.8,.1)):
    """Toby on the floor, knees up, back to the wall"""
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.rectangle(-400,-700,800,690); c.clip(); body(c,0,-470,.62,SHIRT,'plain',300); c.restore(); 
    for k in(-1,1): Q=shape(c,[(k*62,-460),(k*130,-420),(k*160,-300),(k*150,-60),(k*5,-60),(k*6,-280)],WV,9)
    for k in(-1,1): limb(c,[(k*90,-60),(k*120,-330),(k*104,0)],100,70,(.20,.17,.20),10); shape(c,[(k*104-46,-30),(k*104+46,-30),(k*104+64,26),(k*104-64,26)],(.30,.15,.09),9); limb(c,[(k*180,-400),(k*226,-280),(k*90,-250)],74,58,SHIRT,9); hand(c,k*66,-250,.62,-k*1.3,fl=.8,skin=SKN,mir=k,ink=8)
    c.restore(); toby(c,x,y-760*s,.58*s,t,look=look,mouth='worry',brow=.5)
def s_bell(c,t,u,d): s=u*d; CA(c,1.0+.1*u,960,500,t); rect(c,-300,-300,2600,1700,mix(AUB,INK,.5)); shape(c,[(200,620),(1720,620),(1720,1600),(200,1600)],mix(WOOD,INK,.35),14,sp=False); k=ease((s-at('bell','moved')+.1)/.8); bellx(c,960,330,5.0,.20*k+.02*math.sin(t*2)*k); glow(c,300,300,1000,(.22,.30,.5),.6); nite(c,.5)
def nhand(c,x,y,s,t,pose=0,P=None,w=64,env_=0):
    """his hand on the floor: thin arm from under the door, very long jointed fingers. (x,y) = knuckles; pose 0..1 = span stretch"""
    sk=mix(MUS,PALE,.45)
    if P:
        limb(c,P+[(x-60*s,y-26*s)],w,w*.8,sk,9); Q=spl(P+[(x-60*s,y-26*s)],False,8)
        for i in range(3,len(Q)-2,4): q=Q[i]; brush(c,[(q[0]-4,q[1]-w*.42),(q[0]+10,q[1]),(q[0]-4,q[1]+w*.42)],6,INK,.5)
    c.save(); c.translate(x,y); c.scale(s,s); L=lerp(120,300,pose); F=[(-20,20,-.25),(0,8,.0),(12,-4,.22),(18,-14,.45)]
    limb(c,[(-60,-10),(-70,-90+40*pose),(-110*(.4+pose),52)],34,20,sk,8) # thumb
    for i,(dx,dy,f) in enumerate(F[::-1]): E_=(dx+L*(1-.12*abs(i-1)),44-26*(3-i)*.5+i*16); limb(c,[(dx,dy-26),(dx+L*.42,-120+50*pose+i*12),(dx+L*.80,-36+i*12),E_],30,17,sk,8); ell(c,dx+L*.42,-118+50*pose+i*12,10,8,(.56,.50,.46),.9); ell(c,E_[0]+3,E_[1]+2,9,7,(.50,.44,.42))
    shape(c,[(-84,-30),(-20,-58),(44,-40),(50,6),(0,34),(-76,16)],sk,9); dash(c,[(-70,-8),(-10,-20),(40,-10)],6,7,(.42,.16,.14)); c.restore()
def s_fingers(c,t,u,d):
    s=u*d; b=at('fingers','fingers')-.2; k=ease((s-b)/1.6); CA(c,1.2+.18*ease(u),560,600,t); doorfloor(c,t); c.save(); c.rectangle(-600,528,3600,1000); c.clip()
    if s>b-.4: y=lerp(430,660,k); nhand(c,lerp(400,520,k),y,1.25,t,.35,[(330,470),(360,520),(400,y-50)],80); env(c,lerp(560,800,k)+20,y+40,.05,1.15); nhand(c,lerp(400,520,k),y,1.25,t,.35)
    c.restore(); nite(c,.45)
def toeshoe(c,x,y,s):
    """Toby's shoe seen from the side, toe to the left"""
    c.save(); c.translate(x,y); c.scale(s,s); limb(c,[(190,-700),(200,-360),(190,-170)],250,210,(.20,.17,.20),12)
    Q=shape(c,[(300,-180),(316,-40),(310,24),(0,30),(-280,28),(-330,-10),(-300,-70),(-180,-104),(-40,-140),(70,-210),(180,-230)],(.42,.20,.11),12)
    with clip(c,Q): brush(c,[(-320,10),(0,2),(320,6)],30,INK,.85,t0=1,t1=1); brush(c,[(-250,-64),(-150,-88),(-60,-112)],14,(.84,.52,.32),.8); [ell(c,-210+q*30,-50+4*(q%2),6,6,INK) for q in range(4)]
    for q in range(4): brush(c,[(-40+q*36,-132-q*22),(0+q*36,-110-q*22),(20+q*36,-70-q*18)],12,(.86,.80,.66),t0=.7,t1=.7)
    brush(c,[(-150,-104),(-120,-50),(-150,0)],8); quad(c,[(190,24),(312,20),(312,58),(196,58)],INK,0); c.restore()
def walkx(s): # inchworm: (x, stretch)
    T_=[at('walk','one')-.1,at('walk','two')-.1,at('walk','three')-.1]; n=sum(s>q for q in T_); x=620+n*260; k=0
    if n: a=cl((s-T_[n-1])/.55); x=620+(n-1)*260+260*ease(a); k=math.sin(pi*a)
    return x,.25+.55*k
def s_walk(c,t,u,d):
    s=u*d; x,p=walkx(s); CA(c,1.1,lerp(620,1200,ease((s-2.2)/(d-2.6))),620,t); doorfloor(c,t); env(c,430,830,.1,1.1); toeshoe(c,2010,800,.95); nhand(c,x,740,1.3,t,p,[(330,552),(420,640),(x-240,690-60*p)],76); nite(c,.45)
def s_shoe(c,t,u,d): CA(c,1.5+.15*ease(u),1600,660,t); doorfloor(c,t); toeshoe(c,2010,800,.95); nhand(c,lerp(1400,1420,ease(u)),740,1.3,t,.25+.10*ease(u*3),[(330,552),(700,660),(1180,700)],76); nite(c,.45)
def s_lay(c,t,u,d):
    s=u*d; b=at('lay','then')-.1; k=ease((s-at('lay','lay')+.1)/1.6); g=ease((s-at('lay','slid')+.1)/1.3); CA(c,1.3,lerp(1800,700,g*ease((s-b)/(d-b)*1.5)),680,t); doorfloor(c,t); toeshoe(c,2010,800,.95); sk=mix(MUS,PALE,.45)
    X=lerp(1440,330,g); c.save(); c.rectangle(-600,528,3600,1000); c.clip(); g<.97 and nhand(c,X,lerp(770,430,g*g),1.3,t,.25,[(330,552),(lerp(700,320,g),lerp(660,580,g)),(X-240*(1-g),lerp(700,500,g))],76); c.restore()
    if g<=0: P=[(1470,760),(1560,lerp(700,850,k)),(lerp(1600,1900,k),lerp(780,868,k)),(lerp(1640,2300,k),874)]; limb(c,P,40,24,sk,9); ell(c,P[-1][0]+4,876,11,8,(.5,.44,.42)); [brush(c,[(1560+q*180,846),(1572+q*180,862),(1560+q*180,884)],6,INK,.5) for q in range(int(4*k))]; [brush(c,[(1680+q*80,912),(1680+q*80,924),(1680+q*80,936)],8,TAPE,t0=1,t1=1) for q in range(int(9*k))]
    nite(c,.45)
def match(c,x,y,t): brush(c,[(x-6,y+190),(x-2,y+90),(x,y)],20,INK,t0=1,t1=.8); brush(c,[(x-6,y+190),(x-2,y+90),(x,y)],11,(.84,.66,.40),t0=1,t1=.8); gl(c,x,y-40,700+20*math.sin(t*13),(1,.66,.28),.75); shape(c,[(x,y+14),(x+28,y-20),(x+8*math.sin(t*12),y-110),(x-28,y-20)],(1,.66,.20),0); shape(c,[(x,y+8),(x+14,y-14),(x+5*math.sin(t*12),y-62),(x-14,y-14)],(1,.95,.70),0)
def s_letter5(c,t,u,d): rect(c,0,0,W,H,(.05,.04,.08)); CA(c,1.0+.08*u,960,540,t); bust(c,860,400,.95); toby(c,860,400,.95,t,look=(.35,.55),mouth='worry',brow=.4,pr=20); nite(c,.45); match(c,1330,560,t); pinch(c,1326,745,.85,1.1); limb(c,[(1430,1000),(1420,1020),(1540,1300)],120,150,SHIRT,10); paper(c,960,960,620,330,-.03)
def s_size(c,t,u,d): CA(c,1.0+.08*u,960,540,t); rect(c,-200,-200,2400,1500,(.12,.08,.08)); letter(c,t,['(the same as before)','','Shoes:  size 9'],.56+.44*u*d/said('size')*1.3,y=500,h=800,size=150,lh=150,y0=330); nite(c,.35); c.save(); match(c,1640,560,t); c.restore()
def s_mine(c,t,u,d):
    s=u*d; CA(c,1.0+.14*ease(u),960,540,t); rect(c,-200,-200,2400,1500,(.09,.06,.08)); Q=shape(c,[(700,160),(960,110),(1200,180),(1270,400),(1220,560),(1180,640),(1190,820),(1100,960),(880,970),(780,850),(770,660),(700,500),(660,320)],(.46,.26,.15),16)
    with clip(c,Q): dash(c,[(730,190),(960,150),(1170,210),(1230,400),(1180,560),(1140,650),(1150,820),(1080,924),(890,930),(816,840),(810,650),(740,500),(700,320),(730,190)],44,9,(.84,.70,.46)); brush(c,[(780,690),(980,700),(1190,690)],14,INK); poly(c,[(1100,100),(1060,500),(1100,1000),(1500,1000),(1500,100)],INK,.35)
    txt(c,'9',975,410,330,(.92,.80,.54),FELL,edge=10); glow(c,1640,500,900,(1,.62,.26),.55); nite(c,.3)
# ---- the drawer
def s_drawer(c,t,u,d): s=u*d; b=at('drawer','broke')-.1; CA(c,1.05+.1*u,960,520,t); k=ease((s-at('drawer','open'))/.4); drawer(c,t,k,lambda: pile(c,t),pry=1 if s<b+.9 else 0) if s>b-1.2 else (tabletop(c,t),shears(c,960,680-300*ease((s-.3)/1.2),1.3,.5,.12),fist(c,985,870-300*ease((s-.3)/1.2),1.6,.15),limb(c,[(990,1010-300*ease((s-.3)/1.2)),(1020,1240),(1040,1500)],170,200,SHIRT,10)); nite(c,.35)
def pile(c,t,n=26):
    r=np.random.RandomState(7)
    for i in range(n): x,y,a=r.uniform(440,1480),r.uniform(340,700),r.uniform(-.5,.5); c.save(); c.translate(x,y); c.rotate(a); quad(c,[(-170,-90),(170,-90),(170,90),(-170,90)],mix((.86,.80,.66),(.60,.48,.34),r.rand()*.8),7); [brush(c,[(-130,-46+q*34),(0,-50+q*34),(130-q*40,-46+q*34)],6,INK,.75) for q in range(3)]; c.restore()
def s_forty(c,t,u,d):
    s=u*d; a=at('forty','forty')-.2; b=at('forty','and')-.2
    if s<a: CA(c,1.1+.06*u,960,500,t); drawer(c,t,1,lambda: pile(c,t))
    elif s<b:
        CA(c,1.0+.04*(s-a),960,540,t); tabletop(c,t,-200); r=np.random.RandomState(3); Y=[1971,1964,1958,1949,1940,1933]; HT=['9 ft 1','8 ft 7','9 ft 1','7 ft 11','8 ft 2','9 ft 1']
        for i in range(12):
            if s>a+i*.28: letter(c,t,[HT[i%6],'','It is a little too big.'],1,x=r.uniform(380,1540),y=r.uniform(260,780),w=640,h=470,rot=r.uniform(-.35,.35),size=70,lh=82,pc=mix((.88,.84,.72),(.66,.54,.38),r.rand()))
            else: [r.rand() for _ in range(4)]
    else: CA(c,1.1+.05*u,960,500,t); drawer(c,t,1,lambda:(pile(c,t),paper(c,960,490,520,300,-.05,(.95,.93,.84)),txt(c,'Tobias',950,480,120,(.12,.20,.42),HW,rot=-.05)))
    warm(c,.2); nite(c,.2)
def s_note1(c,t,u,d): lhold(c,t,u); letter(c,t,['Tobias.','He does not want a suit.','He wants to FIT.'],u*d/said('note1')*1.02,y=500,h=780,w=1240,size=96,lh=170,font=HW,col=(.12,.20,.42),y0=330,pc=(.95,.93,.84)); thumbs(c,620); nite(c,.15)
def s_note2(c,t,u,d): lhold(c,t,u); letter(c,t,['So make it too big.','Every time.','NEVER let it fit.'],u*d/said('note2')*1.02,y=500,h=780,w=1240,size=108,lh=170,font=HW,col=(.12,.20,.42),y0=330,pc=(.95,.93,.84)); u*d>said('note2') and brush(c,[(440,735),(760,724),(1200,740)],14,(.66,.12,.12),t0=.2); thumbs(c,620); nite(c,.15)
def s_table(c,t,u,d): CA(c,1.0+.10*ease(u),960,560,t); tabletop(c,t,60); c.save(); c.translate(1500,330); c.rotate(pi/2-.05); suit_hang(c,180,0,1.0,1180,560,0,hook=0,sw=0); c.restore(); shears(c,330,300,.8,-.8,.12); olamp(c,1700,330,1.3,1,t); nite(c,.3)
def s_tryon(c,t,u,d):
    s=u*d; b=at('tryon','i',2)-.2
    if s<b: CA(c,1.25+.1*ease(u),1240,560,t); k=ease(s/1.6); shop(c,t,counter=0,forms=0,front_=lambda: (olamp(c,980,860,1.0,1,t),man(c,1280,930,.62,t,lambda c,x,y,q:toby(c,x,y,q,t,look=(0,.5),mouth='flat'),suit=1,tp=1,arms=([(-168,-930),(-330,-820),(-300+60*k,-980+300*k)],None)))); nite(c,.3)
    else: backdrop(c,t,1450); CA(c,1.05+.08*u,960,560,t); bust(c,960,170,1.15,'suit'); k=ease((s-b)/1.2); limb(c,[(360,1200),(480,860),(980,lerp(820,760,k))],190,150,CLO,12); brush(c,[(1000,690),(1010,760),(1000,830)],52,SHIRT,t0=.8,t1=.8); hand(c,1070,760,1.45,pi/2,fl=.9,skin=SKN); fist(c,lerp(1240,960,k),880,1.15,-1.2,-1); limb(c,[(lerp(1300,1000,k),940),(1420,1040),(1600,1250)],150,190,CLO,12); toby(c,960,170,1.15,t,look=(0,.8),mouth='flat'); nite(c,.3)
def inmir(c,t,z=1,shut=1,**k): # what the mirror shows
    def f():
        rect(c,300,-200,1400,1500,mix(AUB,INK,.35)); [brush(c,[(320+i*96,-200),(322+i*96,400),(320+i*96,1200)],6,mix(AUB,(1,.7,.5),.2),.5,t0=1,t1=1) for i in range(14)]
        curtain(c,1130,150,300,720,t,0 if shut else .0); man(c,800,1180,.92,t,lambda c,x,y,q:toby(c,x,y,q,t,**k),suit=1,tp=1,hs=.44)
    return f
def s_mirror(c,t,u,d): CA(c,1.0+.10*ease(u),960,480,t); wallp(c,1500); mirror(c,560,60,800,1100,lambda:(rect(c,300,-200,1400,1500,mix(AUB,INK,.35)),man(c,960,1210,.84,t,lambda c,x,y,q:toby(c,x,y,q,t,mouth='soft' if u<.55 else 'worry',look=(0,0),brow=0 if u<.55 else .6,pr=26 if u<.55 else 17),suit=1,tp=1))); glow(c,260,500,900,(.6,.4,.18),.5); nite(c,.3)
def s_closer(c,t,u,d): # every Monday one step closer
    s=u*d; b=at('closer','every')-.2; CA(c,1.0+.06*u,960,560,t); rect(c,-300,-300,2600,1700,(.13,.09,.15)); boards(c,900,1500,(.24,.16,.16)); glow(c,1560,520,800,(.6,.38,.18),.6)
    for i in range(1,10): brush(c,[(-100,900-i*92),(960,901-i*92),(2100,900-i*92)],4,TAPE,.30,t0=1,t1=1); txt(c,str(i),70,900-i*92-22,44,TAPE,FELL,a=.7)
    n=5; 
    for i in range(n):
        on=s>.5+i*(b-.5)/3.2 if i<3 else s>b+(i-3)*.9
        if on: q=.66*(1-.085*i)*1.0; X=230+i*235; c.save(); c.push_group(); folded(c,X,930,q*1.02,t+i); c.pop_group_to_source(); c.paint_with_alpha(.35+.15*i if i<4 else 1); c.restore()
    man(c,1600,930,.545,t,lambda c,x,y,q:toby(c,x,y,q,t,look=(-.8,0),mouth='worry',brow=.6,pr=18),suit=1,tp=1); nite(c,.35)
def s_sewed(c,t,u,d):
    s=u*d; b=at('sewed','i',2)-.2; N_=['Height  5 ft 9','Chest  38','Arms  33','Shoes  9']
    if s<b: close(c,t,u,suit=1,look=(-.2,.6),mouth='worry',brow=.7,pr=18,mul=.4,z0=1.05,z1=1.14)
    else: CA(c,1.05+.06*u,960,600,t); tabletop(c,t); stitch(c,t,s-b,N_[min(3,int((s-b)/(d-b)*4))]); nite(c,.35)
# ---- the fitting
def s_curtain(c,t,u,d):
    s=u*d; b=at('curtain','the',2)-.2; k=ease((s-b+.6)/1.6); CA(c,lerp(1.0,1.9,k),lerp(960,1240,k),lerp(500,560,k),t); wallp(c,1500); mirror(c,460,40,1000,1100,inmir(c,t,look=(.0,0) if s<1.2 else (.8,0),mouth='worry',brow=.8,pr=17)); nite(c,.42)
def cfeet(c,t,curl=0,z=1,press=None,x=960,talk=0):
    wallp(c,760); shape(c,[(-900,560),(2900,560),(2900,770),(-900,770)],mix(WOOD,INK,.35),11,sp=False); boards(c,760,1500); quad(c,[(412,560),(1508,560),(1508,764),(412,764)],(.02,.01,.02),0); bare(c,x,820,1.25,t,curl); curtain(c,420,-500,1080,1180,t,0,press)
def s_feet(c,t,u,d): CA(c,1.15+.25*ease(u),960,660,t); cfeet(c,t,ease((u-.5)*3)); glow(c,300,500,900,(.5,.32,.15),.35); nite(c,.45)
def press_face(c,t,talk,x=960,y=430,s=1.25):
    def f():
        D1=(.20,.03,.06); LT=(.78,.26,.22)
        ell(c,x,y,215*s,330*s,rad(x-50*s,y-60*s,330*s,(0,(.72,.22,.20,.75)),(.7,(.50,.12,.13,.5)),(1,(.3,.06,.08,0))))
        for m in(-1,1): ell(c,x+m*80*s,y-30*s,62*s,50*s,(.14,.02,.04),.85); brush(c,[(x+m*150*s,y-60*s),(x+m*80*s,y-96*s),(x+m*20*s,y-60*s)],13,LT,.8); brush(c,[(x+m*205*s,y-140*s),(x+m*216*s,y+60*s),(x+m*130*s,y+270*s)],16,D1,.8)
        brush(c,[(x,y-40*s),(x-10*s,y+50*s),(x+14*s,y+74*s)],13,LT,.8); ell(c,x,y+165*s,(95+10*talk)*s,(22+62*talk)*s,(.10,.01,.03),.92); brush(c,[(x-120*s,y+150*s),(x,y+(126-40*talk)*s),(x+120*s,y+150*s)],13,LT,.8)
        for q in range(7): a=-1.2+q*.4; brush(c,[(x+math.sin(a)*225*s,y-math.cos(a)*320*s),(x+math.sin(a)*330*s,y-math.cos(a)*470*s),(x+math.sin(a)*420*s,y-math.cos(a)*640*s)],11,D1,.6)
    return f
def tk(id_,s): return .15+.85*abs(math.sin(s*7.5))*(.6+.4*math.sin(s*3.1)) if 0<s<said(id_)-.05 else 0
def s_ready(c,t,u,d): s=u*d; CA(c,1.0+.10*ease(u),960,470,t); cfeet(c,t,0,press=press_face(c,t,tk('ready',s),y=300+10*math.sin(t*2))); nite(c,.42)
def s_lie(c,t,u,d): s=u*d; close(c,t,u,suit=1,s=1.12,y=460,mouth='open' if s>at('lie','no')-.1 and talkm('lie',s) else 'worry',mo=-.7,brow=.9,pr=15,look=(.65,0),mul=.42,z0=1.06,z1=1.14)
def s_right(c,t,u,d): s=u*d; CA(c,1.15+.10*ease(u),960,400,t); cfeet(c,t,0,press=press_face(c,t,tk('right',s),y=320+8*math.sin(t*2),s=1.35)); nite(c,.42)
def s_iam(c,t,u,d): s=u*d; CA(c,1.5+.35*ease(u),960,400,t); cfeet(c,t,0,press=press_face(c,t,tk('iam',s),y=330,s=1.4)); nite(c,.48)
def s_open(c,t,u,d): k=ease((u*d-.4)/1.7); CA(c,1.5+.3*ease(u),1740,520,t); shop(c,t,counter=0,forms=0,cur=k,inside=lambda: (folded(c,1790,880,.45,t),rect(c,1600,200,400,720,(.02,.01,.03),.80-.55*k)) if k>.05 else None,feet=k<.03); nite(c,.45); glow(c,300,500,900,(.5,.32,.15),.25)
def dark(c,t,g=(.50,.30,.16),x=300): rect(c,-300,-300,2600,1700,(.09,.06,.10)); glow(c,x,500,1300,g,.6)
def s_folded(c,t,u,d):
    s=u*d; b=at('folded','nine')-.2; c.save()
    if s<b: CA(c,1.0+.06*u,960,540,t); dark(c,t); boards(c,930,1500,(.24,.15,.13)); folded(c,960,1000,.68,t)
    else: k=(s-b)/(d-b); CA(c,1.9,960,lerp(900,420,ease(k)),t); dark(c,t); boards(c,930,1500,(.24,.15,.13)); folded(c,960,990,.74,t)
    c.restore(); nite(c,.22)
def s_face(c,t,u,d): CA(c,1.0+.16*ease(u),960,520,t); dark(c,t); zig(c,[(960,1300),(980,1100),(940,960)],330,t,4); chead(c,960,500,1.20,t,.10*math.sin(t*.9)); nite(c,.2)
def s_tape(c,t,u,d):
    k=ease(u*1.1); dark(c,t,x=1600); CA(c,1.0+.06*u,960,540,t); bust(c,760,430,1.0,'suit',0); toby(c,760,430,1.0,t,look=(.75,.35),mouth='worry',brow=1,pr=14); X=lerp(1080,1420,k); Y=lerp(880,640,k)
    tapeline(c,[(560,1040),(610,830),(760,790),(900,lerp(850,800,k)),(X,Y)],40,off=(1-k)*300); tapeline(c,[(X,Y),(X+20,Y+160),(X-20,Y+380+60*math.sin(t*2)*.2)],40); zig(c,[(2050,700),(1760,lerp(900,700,k)),(X+190,Y+20)],120,t,6); lhand(c,X+70,Y,1.5,-pi/2+.15,t,2.0,1,.10); nite(c,.3)
def s_still(c,t,u,d): s=u*d; CA(c,1.05+.14*ease(u),960,500,t); dark(c,t); zig(c,[(960,1300),(980,1100),(940,960)],330,t,4); chead(c,960,430,1.16,t,.16,tk('still',s)); tapeline(c,[(-60,900),(960,800+30*math.sin(t*1.2)),(1980,900)],62); [lhand(c,960+m*640,850,1.9,-m*.35,t,1.9,-m,.12) for m in(-1,1)]; nite(c,.22)
def s_run(c,t,u,d):
    s=u*d; b=at('run','but')-.1
    if s<b: k=ease(s/b); CA(c,1.25,lerp(1000,420,k),560,t,4); shop(c,t,counter=0,forms=0,cur=1,front_=lambda:(olamp(c,980,860,1.,1,t),folded(c,1620,950,.60,t,arm=(-1,[(-150,-960),(-380,-900),(-560,-980),(-760,-900)])),man(c,lerp(1150,330,k),950,.62,t,lambda c,x,y,q:toby(c,x,y,q,t,look=(-.8,0),mouth='open',brow=1,pr=14),suit=1,walk=.8,arms=([(-168,-930),(-330,-840),(-420,-960)],None)))); nite(c,.35)
    else: CA(c,3.1+.2*u,290,620,t,4); j=math.sin(t*34)*(1 if math.sin(t*5)>-.2 else 0); shop(c,t,counter=0); ell(c,310,620,15,18,INK); ell(c,310,620,10,13,OCH); fist(c,316+j*3,626+j*2,.42,-.4); limb(c,[(330+j*3,664),(372,720),(440,840)],46,60,CLO,6); nite(c,.35)
def s_scissors(c,t,u,d):
    s=u*d; b=at('scissors','and')-.1; k=ease(s/max(.4,b)); dark(c,t,x=1500); CA(c,1.02+.1*ease(u),960,540,t,4); bust(c,820,440,1.02,'suit',0); toby(c,820,440,1.02,t,look=(.7,0),mouth='grin' if 0 else 'worry',brow=-.7 if s>b else .8,pr=15); X=lerp(1500,1290,k); Y=lerp(1100,640,k); limb(c,[(1120,1300),(1330,1060),(X,Y+240)],170,130,CLO,11); shears(c,X,Y,1.05,.25,.14+.16*abs(math.sin(t*4))); fist(c,X-34,Y+170,1.25,.15); nite(c,.25)
def s_thread(c,t,u,d):
    s=u*d; b=at('thread','held')-.1 if 0 else said('thread')*.62; k=ease((s-b)/.18); CA(c,1.1+.12*ease(u),960,540,t,3 if s<b else 9); rect(c,-300,-300,2600,1700,mix(MUS,MUD,.5))
    for i in range(7): y=-140+i*200; shape(c,[(-200,y),(600,y+40),(1300,y-10),(2150,y+30),(2150,y+200),(1300,y+170),(600,y+215),(-200,y+180)],mix(MUS,MUD,.6*(i%2)),12); brush(c,[(-100,y+120),(900,y+150),(2000,y+110)],8,INK,.45)
    g=150*k
    if k<=0: brush(c,[(960,-200),(966,300),(960,1300)],26,INK,t0=1,t1=1,pw=.05); brush(c,[(960,-200),(966,300),(960,1300)],15,(.86,.16,.14),t0=1,t1=1,pw=.05)
    else: brush(c,[(960,-200),(990,200),(930+g,470-g)],26,INK,t0=1,t1=.5,pw=.2); brush(c,[(960,-200),(990,200),(930+g,470-g)],15,(.86,.16,.14),t0=1,t1=.5,pw=.2); brush(c,[(960,1300),(930,820),(980-g,590+g)],26,INK,t0=1,t1=.5,pw=.2); brush(c,[(960,1300),(930,820),(980-g,590+g)],15,(.86,.16,.14),t0=1,t1=.5,pw=.2)
    shears(c,lerp(480,640,ease(s/b)),530,1.25,pi/2,lerp(.34,.02,k) if k>0 else .34-.10*ease(s/b)); (limb(c,[(lerp(210,370,ease(s/b)),560),(0,600),(-300,700)],170,200,CLO,11),fist(c,lerp(300,460,ease(s/b)),545,1.5,pi/2)); k>0 and speed(c,960,530,700,40); nite(c,.25)
def cloth(c,P,w0,w1,t=0,n=3):
    limb(c,P,w0,w1,MUS,11); Q=spl(P,False,8); N=len(Q); brush(c,[(p[0]+w0*.2,p[1]+w0*.1) for p in P],w0*.44,MUD,.6,t0=.7,t1=.6)
    for i in range(2,N-2,n): d=Q[i+1]-Q[i-1]; d=d/(np.hypot(*d)+1e-6); m=np.array([-d[1],d[0]]); w=lerp(w0,w1,i/N)*.45; brush(c,[tuple(Q[i]-m*w),tuple(Q[i]+d*w*.4),tuple(Q[i]+m*w)],8,INK,.55)
def undone(c,t,k=1,hands=1.,talk=.5):
    """all nine feet of him, filling the shop"""
    o=(1180,640); q=lambda x,y:(lerp(o[0],x,k),lerp(o[1],y,k)); w=lambda a:a*(.4+.6*k); b=math.sin(t*2)*14
    cloth(c,[q(1900,1100),q(1960,500),q(1660,200),q(1300,80)],w(230),w(260),t); cloth(c,[q(-30,1120),q(-60,420),q(260,160),q(700,70)],w(210),w(240),t) # legs: knees on the walls
    cloth(c,[q(540,60),q(960,20),q(1400,70)],w(330),w(330),t)
    cloth(c,[q(1340,90),q(1760,330+b),q(1560,660),q(1700,880)],w(150),w(96),t); X,Y=q(1700,900); lhand(c,X,Y,2.1*k+.3,pi*.9,t,2.3,1,.2)
    cloth(c,[q(600,90),q(200,360-b),q(380,620),q(250,830)],w(150),w(96),t); X,Y=q(250,860); lhand(c,X,Y,2.1*k+.3,pi*1.08,t,2.3,-1,.2)
    cloth(c,[q(960,40),q(940,140),q(960,250)],w(150),w(130),t); X,Y=q(960,400); chead(c,X,Y,.95*k+.2,t,.18*math.sin(t*1.3),talk)
def s_undone(c,t,u,d):
    s=u*d; k=ease((s-.15)/1.1)**.8; CA(c,1.12-.1*k,960,540,t,10*(1-ease(s/2))+3); wallp(c); boards(c); curtain(c,1630,230,290,590,t,1); door_(c,80,270,250,604,t); undone(c,t,max(.28,k),talk=.9*k); s<.9 and speed(c,960,480,820,50,int(t*12)); glow(c,1100,900,1000,(.6,.36,.16),.5); nite(c,.28); r=np.random.RandomState(1)
    for i in range(30): a=r.uniform(0,2*pi); R=s*900*r.uniform(.4,1.2); pin(c,1100+math.cos(a)*R,560+math.sin(a)*R+200*s*s,a+t*6,60,(.9,.25,.2)) if s<1.8 else None
def s_fill(c,t,u,d):
    s=u*d; a=at('fill','his',1)-.2; b=at('fill','and')-.2; c.save()
    if s<a: CA(c,1.35+.05*u,960,330,t)
    elif s<b: CA(c,1.25,lerp(700,1300,ease((s-a)/(b-a))),520,t)
    else: CA(c,1.0,960,540,t)
    wallp(c); boards(c); curtain(c,1630,230,290,590,t,1); door_(c,80,270,250,604,t); undone(c,t,1,talk=.35+.25*math.sin(t*3))
    c.restore()
    if s>b:
        g=ease((s-b)/(d-b)*1.1); CA(c,1,960,540,t)
        for i,(x0,m) in enumerate(((420,1),(1500,-1),(960,1))):
            q=cl(g*1.5-i*.25); 
            if q>0: X=lerp(x0,960+(x0-960)*.55,q); Y=lerp(300,760,q); limb(c,[(x0,100),(x0+m*60,300),(X,Y-200*q)],70+110*q,60+120*q,CLO,11); cloth(c,[(X,Y-210*q),(X+m*10,Y-120*q),(X,Y)],50+70*q,40+60*q,t); lhand(c,X,Y+60*q,.7+1.5*q,pi+m*.1,t,2.2,m,.22)
    glow(c,1100,900,900,(.6,.36,.16),.45); nite(c,.3)
def s_lamp(c,t,u,d):
    s=u*d; b=at('lamp','out')+.05
    if s<b: f=1 if math.sin(t*23)+math.sin(t*37)>-.6 else 0; CA(c,1.3+.2*u,960,560,t); tabletop(c,t,640); olamp(c,960,800,2.6,f,t); (None if f else nite(c,.8)); lhand(c,lerp(1700,1180,ease(s/b)),520,1.9,-1.75,t,2.1,1,.12); zig(c,[(2150,500),(1900,470),(lerp(1700,1180,ease(s/b))+110,500)],120,t,5); nite(c,.3)
    else: # dark: only the chalk shows
        rect(c,0,0,W,H,(.008,.008,.014)); k=ease((s-b-1.1)/.9)*(1-ease((s-b-2.6)/.5)); CA(c,1+.1*(s-b),960,500,t)
        for m in(-1,1):
            for q in(-1,1): brush(c,[(960+m*150-76,430-76*q),(960+m*150,430),(960+m*150+76,430+76*q)],30,(.45,.66,1),k*.9)
        brush(c,[(760,640),(960,700),(1160,640)],22,(.45,.66,1),k*.9)
# ---- after
def s_found(c,t,u,d):
    s=u*d; b=at('found','the',2)-.2
    if s<b: CA(c,1.2+.06*u,800,640,t); shop(c,t,sky='day',counter=0,lampon=0,dopen=1,front_=lambda:(lying(c,820,960,.72,t),lady(c,440,960,.62,t,lambda c,x,y,q:nell(c,x,y,q,t,look=(.7,.6),mouth='worry',brow=.9),(None,[(140,-920),(260,-800),(330,-690)])))); glow(c,200,500,1000,(.55,.62,.70),.45)
    else: CA(c,1.5+.12*u,300,720,t); shop(c,t,sky='day',counter=0,lampon=0,dopen=1,front_=lambda:[ell(c,x,y,w,w*.22,(.90,.95,1),.95) for x,y,w in((200,890,110),(330,930,80),(430,980,60),(150,950,90),(520,1000,40))]); glow(c,200,500,1000,(.55,.62,.70),.4)
def lying(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for k in(0,1): limb(c,[(560,-60-k*40),(820,-80-k*50),(1060,-20-k*30)],100,72,CLO,10); shape(c,[(1050,-70-k*30),(1110,-80-k*30),(1120,10-k*30),(1050,16-k*30)],INK,8)
    Q=shape(c,[(120,-150),(400,-170),(620,-140),(640,-20),(400,10),(140,0)],CLO,11); limb(c,[(200,-110),(330,-30),(470,10)],80,62,CLO,10); hand(c,510,12,.72,pi/2,fl=.9,skin=SKN); c.restore(); toby(c,x-20*s,y-80*s,.46*s,t,rot=-pi/2+.1,blink=1,mouth='flat',seam=0,glasses=0)
def s_cold(c,t,u,d): s=u*d; close(c,t,u,who='nell',mouth='open' if talkm('cold',s) else 'worry',mo=-.6,brow=1,look=(0,.5),tears=1,bgx=400,mul=.1,bg=dict(sky='day',lampon=0,dopen=1),z0=1.05,z1=1.12)
def petals(c,t,n=40): r=np.random.RandomState(3); [ell(c,((r.rand()+t*.03)%1)*2100-100,((r.rand()+t*.05)%1)*1150,10,6,(1,.80,.86),.95,rot=t+i) for i in range(n)]
def s_after(c,t,u,d): CA(c,1.02+.14*ease(u),900,560,t); street(c,t,'spring',0,lambda:(suit_hang(c,640,560,.26,920,500,t,hook=0,col=(.90,.88,.84),sw=.3),suit_hang(c,850,560,.26,920,500,t+1,hook=0,sw=.3)),lit=0); petals(c,t)
def s_well(c,t,u,d):
    s=u*d; b=at('well','they',1)-.2
    if s<b: CA(c,1.45+.08*u,1260,420,t); shop(c,t,sky='spring',snow=0,lampon=0,person=sit(c,t,(0,0),'soft',suit=1,y=315,seam=.001)); glow(c,300,200,1300,(.7,.6,.45),.45)
    else: k=ease((s-b)/2.5); CA(c,1.0,960,540,t); backdrop(c,t,660,1.6,.2,sky='spring',snow=0,lampon=0); CA(c,1.0,960,560,t); man(c,960,1190,.80+.02*k,t,lambda c,x,y,q:toby(c,x,y-26*k,q,t,mouth='soft',blink=0,seam=.001),suit=1); glow(c,300,200,1300,(.7,.6,.45),.35)
def s_song(c,t,u,d):
    s=u*d; b=at('song','last')-.2
    if s<b: CA(c,1.3+.05*u,960,500,t); kitchen(c,t); [bust(c,660,420,.66,'apron',0),nell(c,660,420,.66,t,look=(.8,0),mouth='flat',brow=.3)]; bust(c,1260,400,.68,'suit',0); toby(c,1260,400,.68,t,mouth='soft',blink=0,look=(0,.0),seam=.001); table_(c)
    else: c.save(); CA(c,1.6,700,400,t); kitchen(c,t); c.restore(); full(c,(.05,.04,.07),None,.35); CA(c,1.0+.10*ease((s-b)/(d-b)),960,520,t); bust(c,960,440,1.05,'apron',0); nell(c,960,440,1.05,t,look=(.15,0),mouth='open' if s>at('song','what') and talkm('song',s) else 'worry',mo=-.6,brow=.6)
def kitchen(c,t):
    wallp(c,900,(.20,.28,.28)); boards(c,880); pane(c,860,150,220,290,0,'day',t); [drape(c,800+q*230,116,110,360,(.72,.40,.28),1-2*q) for q in(0,1)]; brush(c,[(770,112),(970,110),(1170,112)],18,OCH,t0=1,t1=1,pw=.05); shape(c,[(1480,230),(1840,230),(1840,262),(1480,262)],WOOD,9,sp=False); [shape(c,[(1510+q*80,170),(1566+q*80,170),(1560+q*80,230),(1516+q*80,230)],[(.84,.80,.68),(.50,.16,.18),(.24,.42,.44),(.84,.60,.24)][q],8) for q in range(4)]; shape(c,[(150,200),(390,200),(390,480),(150,480)],OCH,10,sp=False); quad(c,[(176,226),(364,226),(364,454),(176,454)],(.80,.74,.62),7); toby(c,232,330,.13,1.0,mouth='smile',blink=0); nell(c,312,336,.13,1.0,mouth='smile',blink=0); [body(c,232+q*80,386,.13,CLO if q==0 else (.92,.9,.86),'plain',300) for q in(0,1)] ; glow(c,960,200,900,(.6,.55,.42),.35)
def table_(c): shape(c,[(300,790),(1620,790),(1660,850),(260,850)],(.50,.30,.18),12,sp=False); quad(c,[(330,850),(1590,850),(1590,1300),(330,1300)],(.34,.19,.13),10); [(shape(c,[(x-50,730),(x+50,730),(x+40,796),(x-40,796)],(.86,.82,.70),8),brush(c,[(x-10,716),(x+6,680),(x-6,644)],8,(.95,.95,.9),.4)) for x in(560,1160)]
def s_inthere(c,t,u,d):
    s=u*d; a=at('inthere','and',1)-.15; b=at('inthere','in')-.3; k=ease(s/1.0); rot=.14*ease((s-a)/2.5); c.save(); CA(c,1.6,1260,400,t); kitchen(c,t); c.restore(); full(c,(.05,.04,.07),None,.4); CA(c,1.0+.16*ease(u),960,500,t); bust(c,960,440,1.05,'suit',0); toby(c,960,440,1.05,t,rot=rot,mouth='smile' if s>.2 else 'soft',mo=.1+.5*ease((s-a)/3),look=(.8*math.sin(max(0,s-a)*2.1),-.75*ease((s-a)/.5)),pr=22,seam=.001+.4*ease((s-b)/2),blink=0); nite(c,.10+.3*ease(u))
def s_form(c,t,u,d):
    s=u*d; CA(c,1.25+.35*ease(u),1000,lerp(600,520,ease(u)),t); wallp(c); shape(c,[(-900,690),(2900,690),(2900,884),(-900,884)],mix(WOOD,INK,.35),11,sp=False); boards(c); bolts(c,1260,180,420,480); [form(c,x,900,.62,t,0,cc) for x,cc in((420,(.56,.46,.44)),(640,(.48,.42,.44)))]; form(c,1000,960,.70,t,ease((s-at('form','sad')+1.2)/1.5)*.9+.25,(.84,.66,.54),1); glow(c,300,300,1000,(.5,.42,.35),.4); nite(c,.30)
def s_needle(c,t,u,d): # the shadow has the hands that the form does not
    s=u*d; CA(c,1.0+.10*ease(u),960,540,t); rect(c,-300,-300,2600,1700,(.16,.19,.34)); [brush(c,[(-200+i*120,-200),(-198+i*120,400),(-200+i*120,900)],6,(.24,.28,.46),.6,t0=1,t1=1) for i in range(20)]; quad(c,[(420,-100),(1800,-100),(1900,860),(560,860)],(.36,.44,.66),0); boards(c,880,1500,(.20,.20,.32)); sh=(.07,.08,.17)
    c.save(); c.translate(1110,900); c.scale(.72,.68)
    shape(c,[(-60,-980),(60,-980),(180,-900),(190,-700),(150,-560),(170,-330),(-170,-330),(-150,-560),(-190,-700),(-180,-900)],sh,0); ell(c,0,-1090,98,124,sh); poly(c,[(-96,-1130),(-70,-1230),(40,-1240),(104,-1160),(90,-1110)],sh); limb(c,[(0,-960),(0,-1010)],70,70,sh,0); limb(c,[(0,-340),(0,0)],30,30,sh,0); [limb(c,[(0,-120),(q*110,0)],22,18,sh,0) for q in(-1,1)]
    j=7*math.sin(t*7)+4*math.sin(t*13); k=.5+.5*math.sin(t*.9); ax,ay=430-46*(1-k)+j,-800+j; bx,by=620,-700
    def L_(P,a,b): Q=spl(P,False,8); [ell(c,q[0],q[1],lerp(a,b,i/len(Q))/2,lerp(a,b,i/len(Q))/2,sh) for i,q in enumerate(Q)]; brush(c,P,(a+b)/2,sh,t0=1,t1=1,pw=.05)
    L_([(140,-860),(290,-700),(ax-60,ay+60)],76,46); L_([(ax-60,ay+60),(ax-20,ay+16)],46,18); L_([(ax-70,ay+40),(ax-40,ay-6),(ax-4,ay+4)],26,14)
    L_([(120,-780),(330,-500),(bx-30,by+70)],76,46); L_([(bx-30,by+70),(bx+10,by+10)],44,18); L_([(bx-50,by+50),(bx-30,by+4),(bx-4,by+4)],26,14)
    brush(c,[(bx+2,by-150),(bx+2,by-40),(bx+2,by+20)],11,sh,t0=.9,t1=.5); ell(c,bx+2,by-136,3.4,13,(.36,.44,.66)); brush(c,[(ax-120,ay+150),(ax-50,ay+30),(ax+10,ay-10),(bx-26-50*(1-k)+j,by-136+j)],6,sh,t0=1,t1=1); c.restore()
    form(c,560,1010,.80,t,.9,(.70,.62,.60),1); nite(c,.35)
def s_never(c,t,u,d): CA(c,1.0+.08*ease(u),960,560,t); tabletop(c,t,60); c.save(); c.translate(1500,330); c.rotate(pi/2-.05); suit_hang(c,180,0,1.0,1180,560,0,hook=0,sw=0); c.restore(); tapeline(c,[(160,880),(700,905),(1500,860)],44); glow(c,300,100,1100,(.6,.45,.25),.45)
def thing(c,t,u,s_=1.1,y=450,talk=0,seam=1,**k): rect(c,-300,-300,2600,1700,(.10,.06,.10)); glow(c,300,420,1100,(.6,.34,.16),.6); CA(c,1.0+.09*ease(u),960,500,t); bust(c,960,y,s_,'suit',0); k.setdefault('mouth','soft'); toby(c,960,y,s_,t,seam=seam,blink=0,**k)
def s_iwas(c,t,u,d): s=u*d; thing(c,t,u,seam=.4+.6*ease(s/1.5),mouth='open' if 0<s<said('iwas') else 'soft',mo=-.8); nite(c,.3)
def s_again(c,t,u,d): # his shadow is nine feet tall
    CA(c,1.0+.05*u,960,540,t); rect(c,-300,-300,2600,1700,(.44,.27,.20)); [brush(c,[(-200+i*120,-200),(-198+i*120,400),(-200+i*120,900)],6,(.58,.38,.26),.5,t0=1,t1=1) for i in range(20)]; boards(c,900); [(brush(c,[(1780,900-i*92),(1800,900-i*92),(1830,900-i*92)],8,TAPE,t0=1,t1=1),txt(c,str(i),1870,900-i*92,50,TAPE,FELL)) for i in range(1,10)]; sh=(.10,.05,.08); k=ease(u*1.6); h=lerp(560,890,k); c.save(); c.translate(1250,905); q=h/890; c.scale(.55+.45*q,q)
    for m in(-1,1): limb(c,[(m*60,0),(m*66,-200),(m*50,-430)],60,80,sh,0); limb(c,[(m*150,-720),(m*240,-520),(m*190,-280)],66,48,sh,0); hand(c,m*190,-220,.9,pi,flat=sh,fl=2.0,mir=m)
    shape(c,[(-70,-760),(70,-760),(170,-710),(150,-420),(-150,-420),(-170,-710)],sh,0); ell(c,0,-820,62,78,sh); c.restore()
    man(c,640,950,.58,t,lambda c,x,y,q_:toby(c,x,y,q_,t,mouth='soft',blink=0,seam=1),suit=1); glow(c,200,700,900,(.9,.55,.24),.45); nite(c,.3)
def s_again2(c,t,u,d): # the back of his head
    s=u*d; dark(c,t); CA(c,1.05+.12*ease(u),960,560,t); body(c,960,930,1.1,CLO,'plain',330); shape(c,[(820,760),(1100,760),(1140,960),(780,960)],SKN,11)
    for k in(-1,1): shape(c,[(960+k*225,470),(960+k*276,452),(960+k*286,530),(960+k*256,590),(960+k*215,580)],SKN,9)
    Q=shape(c,[(716,560),(690,380),(720,220),(840,110),(990,90),(1140,140),(1220,290),(1226,440),(1204,560),(1130,720),(960,760),(790,720)],HAIR,12)
    with clip(c,Q): [brush(c,[(960+i*18,100),(960+i*42,380),(960+i*34,740)],11,(.78,.46,.24) if i%2 else INK,.55) for i in range(-6,7)]; poly(c,[(1080,60),(1120,400),(1060,800),(1400,800),(1400,60)],INK,.4)
    g=14+12*ease((s-.5)/1.5); shape(c,[(960-4,250),(960+g,420),(960+g*.9,640),(960,900),(960-g,640),(960-g,420)],MUS,9); [brush(c,[(960-g-22,290+i*66),(960,296+i*66),(960+g+22,288+i*66)],9,(.16,.07,.08),t0=.8,t1=.8) for i in range(10)]; [pin(c,960+(-1)**i*(g+20),330+i*130,(-1)**i*1.1,60,((.85,.20,.16),(.95,.78,.25))[i%2],1.2) for i in range(5)]
    brush(c,[(700,960),(960,1010),(1220,960)],60,SHIRT,t0=.5,t1=.5); nite(c,.25)
def s_wear(c,t,u,d): s=u*d; k=ease((s-at('wear','seams')+.2)/.5); thing(c,t,u,1.35,430,mouth='open' if talkm('wear',s) else 'soft',mo=-.75,look=(0,0)); 
def s_wear_x(c,t,k):
    pass
def _wear(c,t,u,d):
    s=u*d; b=at('wear','so')-.2; k=ease((s-at('wear','go')+.1)/.7)
    if s<b:
        rect(c,-300,-300,2600,1700,(.10,.06,.10)); CA(c,2.1+.15*u,760,640,t); bust(c,960,450,1.1,'suit',0); toby(c,960,450,1.1,t,seam=1,blink=0,mouth='soft',look=(-.2,0))
        g=26*k; 
        if k>0: P=[(730,545),(752,640),(786,706),(830,756)]; brush(c,P,g*2+12,INK,t0=.1,t1=.1); brush(c,P,g*2,MUS,t0=.1,t1=.1); [brush(c,[(p[0]-24,p[1]+10),(p[0],p[1]),(p[0]+24,p[1]-10)],6,(.70,.14,.14)) for p in spl(P,False,2)]; [brush(c,[(p[0]-8,p[1]),(p[0],p[1]+6),(p[0]+10,p[1])],4,INK,.6) for p in spl(P,False,5)]
        nite(c,.28)
    else: thing(c,t,u,1.12,mouth='open' if talkm('wear',s) else 'soft',mo=-.75,look=(0,0),rot=.07*ease((s-b)/2)); nite(c,.25)
s_wear=_wear
def s_last(c,t,u,d):
    s=u*d; e=said('last'); k=ease((s-.1)/1.1); x=ease((s-e-1.0)/.25); fl=1 if s<e+1.0 or x>=1 or math.sin(t*40)>0 else .2; rect(c,-300,-300,2600,1700,(.08,.05,.09)); glow(c,300,420,1100,(.6,.34,.16),.6*fl); c.save(); CA(c,1.0+.16*ease(u),960,480,t); bust(c,960,430,1.12,'suit',0); toby(c,960,430,1.12,t,rot=.12,seam=1,blink=0,mouth='open' if 0<s<e-.1 else 'smile' if s>e+.2 else 'soft',mo=-.8 if s<e else .2+.5*x,xeyes=x,pr=20); c.restore()
    y=lerp(1200,860,k); tapeline(c,[(-80,y+120),(960,y-10+14*math.sin(t*1.4)),(2000,y+120)],lerp(40,84,k)); [limb(c,[(960+m*1000,y+560),(960+m*820,y+330),(960+m*(700-30*k),y+150)],210,170,CLO,12) or hand(c,960+m*(660-30*k),y+50,2.1,-m*.35,fl=.8+.9*x,skin=mix(SKN,mix(MUS,PALE,.4),x),mir=-m,ink=9,spread=.08) for m in(-1,1)]; nite(c,.22 if fl==1 else .7)
    if s>e+4.3: rect(c,-100,-100,2200,1300,(0,0,0),ease((s-e-4.3)/.6))
F={k[2:]:v for k,v in list(globals().items()) if k.startswith('s_') and callable(v)}
