from setl import *
import json
D_=os.path.dirname(os.path.abspath(__file__)); _t=json.load(open(D_+'/tl.json')); _T={q[0]:q for q in _t['T']}; _i=[q[0] for q in _t['T']]
def at(id_,word,n=0):
    """seconds into the line when a word starts"""
    k=_i.index(id_); L=[w for w in _t['caps'] if w[3]==k and re.sub(r'\W','',w[2]).lower()==word]; return L[n][0]-_T[id_][1]
import re
CA=lambda c,z,x,y,t,sh=2: cam(c,z,x,y,t,sh)
warm=lambda c,a=.35: glow(c,1500,560,1100,(.50,.34,.14),a)
def desk_sam(c,t,look=(0,0),mouth='flat',**k): return lambda: sam(c,1300,395,.46,t,look=look,mouth=mouth,**k)
# ---- opening
def s_ext(c,t,u,d): CA(c,1.0+.10*ease(u),960,560,t); hotel(c,t); rain(c,t,90,.28)
def s_ring1(c,t,u,d): CA(c,1.02+.12*u,960,600,t); deskclose(c,t); r=u*d>at('ring1','calling')-.3; phone(c,960,820,2.3,0,r and math.sin(t*3)>-.4,t); glow(c,1500,200,1000,(.6,.42,.18),.5); night_mul(c,.25)
def s_no4(c,t,u,d):
    s=u*d
    if s<at('no4','floor')+1.0: CA(c,1.25-.05*u,960,430,t); hotel(c,t,sign=1); rain(c,t,90,.28); night_mul(c,.35)
    else:
        rect(c,0,0,W,H,(.02,.03,.045)); k=ease((s-at('no4','floor')-1.0)/.25); c.save(); c.translate(960,520); z=1.12-.12*k+.02*(s); c.scale(z,z); txt(c,'THERE IS NO',0,-130,130,(1,1,.95),edge=20,rot=-.02); txt(c,'FOURTH FLOOR',0,50,190,(1,.36,.26),edge=24,rot=-.02); c.restore(); rain(c,t,70,.25)
def s_desk(c,t,u,d): CA(c,1.0+.12*ease(u),1000+120*ease(u),540,t); lobby(c,t,h=11,m=20,person=desk_sam(c,t,(-.1,0),'soft')); warm(c)
def s_desk2(c,t,u,d):
    s=u*d; a=at('desk2','keys')+.7; b=at('desk2','plant')+.7
    if s<a: CA(c,2.0+.1*u,1280,330,t); lobby(c,t,h=1,m=10,person=desk_sam(c,t,(0,-.7),'flat'))
    elif s<b: CA(c,2.1,1800,700,t); lobby(c,t,h=2,m=0); limb(c,[(1500,420),(1600,470),(1690,540)],56,44,VEST,8); hand(c,1720,560,.62,1.9,fl=.7,ink=7,spread=.05,skin=(.84,.62,.47)); shape(c,[(1716,540),(1810,540),(1806,620),(1722,620)],(.45,.55,.56),9); limb(c,[(1806,600),(1850,580),(1880,550)],18,12,(.45,.55,.56),7); [ell(c,1884+q*6,570+((t*300+q*70)%200),5,9,(.6,.85,.95)) for q in range(4)]
    else:
        k=ease((s-b)/(d-b)); no_=math.sin(t*1.4)*.05; CA(c,2.1+.2*k,1300,470,t); lobby(c,t,h=2,m=40,person=lambda: sam(c,1300,405+34*k,.46,t,rot=.10*k+no_,blink=min(1,.45+.6*k),mouth='flat'))
    warm(c)
def s_coat(c,t,u,d):
    CA(c,1.25+.45*ease(u),lerp(1200,1560,ease(u)),500,t); lobby(c,t,h=11,m=0,coat=1,coffee=0); warm(c,.25); night_mul(c,.2)
def s_note(c,t,u,d):
    CA(c,1.0+.12*u,960,640,t); deskclose(c,t); lamp(c,1560,520,1.6); k=ease((u*d-at('note','note')+.5)/.5); paper(c,860,760,640,420,-.08); txt(c,'For the night clerk',860,700,58,(.10,.11,.20),HW,rot=-.08); phone(c,330,640,1.2,0,0,t); night_mul(c,.2)
def notep(c,t,u,d,n,lines,ext=None):
    CA(c,1.05+.06*u,960,540,t); deskclose(c,t); glow(c,1500,100,1200,(.7,.5,.22),.5); paper(c,960,560,1300,900,.02); c.save(); c.rotate(.02); txt(c,n,470,290,190,(.62,.12,.10),HW); write(c,lines,0,u*1.55,88,440,470,120); c.restore()
    if ext: ext()
    glow(c,300,900,700,(.2,.1,.05),.2)
def s_n1(c,t,u,d): notep(c,t,u,d,'1.',['Never leave the desk','between 3 and 4.'],lambda: clock(c,1390,330,100,3,m=int(60*u)))
def s_n2(c,t,u,d): notep(c,t,u,d,'2.',['If the elevator opens and','nobody is inside, say','"good evening."','Always be polite.'])
def s_n3(c,t,u,d): notep(c,t,u,d,'3.',['If a room calls','that we do not have,','LET IT RING.'],lambda: brush(c,[(430,745),(700,735),(1000,748)],12,(.62,.12,.10),t0=.2) if u>.62 else None)
def closebg(c,t,tone=0):
    CA(c,1.0,960,540,t); 
    lobby(c,t,h=3,m=7,nodoor=tone==2)
def closeup(c,t,u,x=960,y=500,s=1.18,bgx=1300,z0=1.0,z1=1.08,mul=.25,nodoor=0,h=3,m=7,coat=0,ele=0,coldc=None,**k):
    c.save(); CA(c,1.9,bgx,430,t); lobby(c,t,h=h,m=m,nodoor=nodoor,ele=ele,coffee=0); c.restore(); full(c,(.02,.05,.07),None,.42)
    CA(c,lerp(z0,z1,ease(u)),960,540,t); sam(c,x,y,s,t,coat,**k); warm(c,.4) if not coldc else glow(c,300,400,1100,coldc,.45); night_mul(c,mul)
def s_laugh(c,t,u,d): closeup(c,t,u,mouth='smile' if u<.62 else 'soft',mo=.3*abs(math.sin(t*6)) if u<.4 else 0,look=(-.4,.4) if u<.5 else (0,0),bgx=1250,h=11,m=30)
def s_weeks(c,t,u,d): CA(c,1.7+.3*u,760,330,t); lobby(c,t,h=(int(u*40)%12)+1,m=(u*900)%60,person=desk_sam(c,t)); warm(c)
def s_tue(c,t,u,d):
    s=u*d; b=at('tue','phone')-.35
    if s<b: CA(c,2.5+.25*u,700,270,t); lobby(c,t,h=3,m=7 if s>at('tue','three')-.2 else 6); night_mul(c,.35)
    else: k=(s-b); CA(c,1.05+.05*k,960,640,t); deskclose(c,t); phone(c,960,820,2.4,0,math.sin(t*3.6)>-.5,t); glow(c,1500,200,1000,(.6,.42,.18),.4); night_mul(c,.35)
def s_sw1(c,t,u,d): CA(c,lerp(1.5,1.0,ease(u*1.1)),lerp(620,960,ease(u*1.1)),lerp(300,480,ease(u*1.1)),t); deskclose(c,t); board(c,t,36); night_mul(c,.25)
def s_sw2(c,t,u,d): z=1.0+1.0*ease((u-.25)/.5); CA(c,z,960,lerp(480,620,ease((u-.25)/.5)),t); deskclose(c,t); board(c,t,37,pencil=0); night_mul(c,.35)
def s_sw3(c,t,u,d): CA(c,2.0+.5*ease(u),lerp(960,1010,u),640,t); deskclose(c,t); board(c,t,37); night_mul(c,.35)
def s_let(c,t,u,d):
    s=u*d; b=at('let','then')-.1; e=at('let','and',1)-.15
    if s<b: closeup(c,t,u,look=(-.75,.55),mouth='worry',brow=.5,pr=22,mul=.4)
    elif s<e: CA(c,1.7,960,600,t); deskclose(c,t); board(c,t,37 if s<at('let','light')+.3 else 36); night_mul(c,.4)
    else: CA(c,1.0+.04*u,960,480,t); deskclose(c,t); board(c,t,36); night_mul(c,.35)
def s_woman(c,t,u,d):
    CA(c,1.25+.10*ease(u),1180,520,t); lobby(c,t,h=7,m=2,person=desk_sam(c,t,(-.8,0),'soft'))
    k=ease(u/.3); X=lerp(420,800,k); woman(c,X,560+(math.sin(t*9)*6 if k<1 else 0),.62,t,look=(.7,0),mouth='flat',blink=max(.35,blink(t,3.1)),brow=.2); shape(c,[(X-330,900),(X-120,900),(X-120,1100),(X-330,1100)],(.50,.26,.16),11); glow(c,100,300,1500,(.6,.5,.35),.5)
def s_woman2(c,t,u,d):
    c.save(); CA(c,1.7,560,470,t); lobby(c,t,h=7,m=2,coffee=0); c.restore(); full(c,(.02,.05,.07),None,.35); CA(c,1.0+.10*ease(u),960,520,t)
    s=u*d; up=ease((s-at('woman2','people')+.2)/.3)*(1-ease((s-at('woman2','they'))/.3)); woman(c,960,500,1.12,t,look=(.2*(1-up),-.9*up),mouth='open' if math.sin(t*15)>0 and s<d-1.3 else 'soft',mo=.05,blink=max(.28,blink(t,3.1)),brow=.35); glow(c,200,300,1500,(.6,.5,.35),.5)
def s_sorry(c,t,u,d):
    s=u*d; b=at('sorry','above')-.2
    if s<b: closeup(c,t,u,look=(-.5 if s<at('sorry','not')-.4 else .5,0),mouth='soft' if s<2 else 'flat',mul=.05,h=7,m=5)
    else: k=(s-b)/(d-b); CA(c,1.7+.25*k,960,lerp(420,200,ease(k)),t); hotel(c,t); rain(c,t,60,.25)
def backsam(c,x,y,s,t,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); shape(c,[(-80,150),(80,150),(100,320),(-100,320)],mix(SKIN,SKD,.5),8); shape(c,[(-300,330),(-90,270),(90,270),(300,330),(370,460),(390,1200),(-390,1200),(-370,460)],(.36,.25,.17),12); brush(c,[(0,290),(6,700),(0,1100)],10)
    for k in(-1,1): shape(c,[(k*215,-10),(k*262,-22),(k*270,50),(k*240,104),(k*205,96)],(.84,.62,.47),8)
    shape(c,[(-235,120),(-250,-40),(-262,-170),(-310,-215),(-240,-262),(-262,-345),(-170,-338),(-140,-425),(-60,-372),(10,-440),(60,-378),(150,-418),(165,-335),(262,-330),(240,-245),(310,-190),(258,-140),(250,-40),(235,120),(120,190),(60,150),(0,200),(-60,150),(-120,190)],(.10,.10,.14),10,sp=False)
    for a in[(-150,-240),(-70,-300),(20,-320),(110,-290),(180,-220)]: brush(c,[a,(a[0]*1.0,a[1]+110),(a[0]*.9,a[1]+260)],13,(.24,.34,.40))
    c.restore()
def s_count(c,t,u,d):
    CA(c,1.05,960,540,t); hotel(c,t,flick=0); s=u*d
    for j,q in enumerate((0,.35,.7)):
        a=(s-at('count','three')-q)/.2
        if a>0: txt(c,str(3-j) if 0 else str(j+1),510,340+(2-j)*158,120*(1.3-.3*ease(a)),(1,.80,.30),edge=22)
    backsam(c,1500,760,.72,t); rain(c,t,110,.32)
def s_tue2(c,t,u,d): CA(c,1.15+.10*u,1130,560,t); lobby(c,t,ring=math.sin(t*3.6)>-.5 and u*d>at('tue2','rang')-.3,person=desk_sam(c,t,(-.9,.6),'worry',brow=.5)); warm(c,.2); night_mul(c,.4)
def recv(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); shape(c,[(-178,40),(-150,-6),(0,-16),(150,-6),(178,40),(170,84),(108,82),(96,40),(-96,40),(-108,82),(-170,84)],(.13,.13,.17),11); brush(c,[(-140,8),(0,-4),(110,4)],9,(.45,.5,.58),.8); c.restore()
def onphone(c,t,u,x=960,y=500,s=1.18,col=None,**k):
    closeup(c,t,u,x,y,s,**k); hx,hy=x+300*s,y+70*s; recv(c,hx-20*s,hy+20*s,1.25*s,1.38); limb(c,[(hx+230*s,y+960*s),(hx+190*s,y+480*s),(hx+50*s,hy+110*s)],120*s,84*s,(.36,.25,.17) if k.get('coat') else VEST,10); hand(c,hx+20*s,hy+40*s,1.15*s,-.9,fl=.62,skin=(.84,.62,.47),mir=1,ink=8,spread=.05)
def s_pick(c,t,u,d):
    CA(c,1.05+.12*ease(u),960,640,t); deskclose(c,t); k=ease((u*d-at('pick','picked')+.1)/.6); phone(c,960,840,2.4,1 if k>0 else 0,k<=0 and math.sin(t*3.6)>-.5,t)
    h=lambda y,s_: (hand(c,960,y,2.3,pi+.05,fl=.9,skin=(.84,.62,.47),ink=8,spread=.10),limb(c,[(960,y-60),(1010,y-420),(1100,y-900)],160,220,VEST,12))
    if k>0: recv(c,960,480-560*k,2.4,.1*k); h(420-560*k,1)
    else: h(lerp(-200,420,ease(u*d/max(.3,at('pick','picked')))),1)
    glow(c,1500,200,1000,(.6,.42,.18),.4); night_mul(c,.35)
def s_breath(c,t,u,d): onphone(c,t,u,look=(.35,.1),mouth='worry',brow=.35,pr=20,mul=.4,z1=1.14)
def bigline(c,t,u,s1,s2,col=(1,.36,.26)):
    rect(c,0,0,W,H,(.03,.05,.07)); r=np.random.RandomState(int(t*8)); P=[(x,540+math.sin(x*.013+t*9)*r.uniform(10,90)*math.exp(-((x-960)/520)**2)*(1 if u<.62 else .06)) for x in range(-20,1960,44)]; brush(c,[tuple(p) for p in P],10,col,.55,t0=1,t1=1,n=2)
def s_dont(c,t,u,d,o='dont'):
    bigline(c,t,u,0,0); CA(c,1.0+.05*u,960,540,t,4); s=u*d
    for q,(w,x,y,z,i) in enumerate((("DON'T GET IN",960,380,150,"dont"),("THE ELEVATOR",960,680,190,"the"))):
        a=(s-at(o,i))/.12
        if a>0: txt(c,w,x+math.sin(t*31+q)*2,y,z*(1.2-.2*ease(a)),(1,1,.95) if q==0 else (1,.36,.26),edge=26,rot=-.02)
def s_dead(c,t,u,d): onphone(c,t,u,look=(0,0),mouth='worry',brow=.7,pr=18,mul=.45,z0=1.1,z1=1.16)
def s_voice(c,t,u,d):
    s=u*d; b=at('voice','i')-.2
    if s<b: closeup(c,t,u,look=(-.3,.6),mouth='flat',brow=.5,pr=20,mul=.42)
    else: closeup(c,t,u,x=960,y=520,s=1.45,look=(0,0),mouth='worry',brow=.8,pr=16,mul=.5,z1=1.2)
def s_ding(c,t,u,d): CA(c,1.35+.25*ease(u),lerp(900,420,ease(u*1.6)),540,t); lobby(c,t,needle=4.0,person=desk_sam(c,t,(-1,0),'worry',brow=.8,pr=18)); night_mul(c,.5); glow(c,960,300,500,(1,.7,.3),.5*math.exp(-abs(u*d-at('ding','ding'))*3))
def s_dial(c,t,u,d): s=u*d; b=at('dial','it')-.2; CA(c,2.7+.5*ease(u),355,lerp(300,260,u),t); lobby(c,t,needle=lerp(2.5+1.5*math.sin(s*1.3)*0+.5,4.1,ease((s-b)/.4)) if s>b-.0 else 2.2+.8*math.sin(s*2)); night_mul(c,.42)
def s_open(c,t,u,d):
    s=u*d; o=ease((s-at('open','doors')+.1)/1.4); CA(c,1.4+.2*u,470,540,t); lobby(c,t,ele=o,needle=lerp(4.1,1,ease(s/max(.5,at('open','doors')-.3)))); night_mul(c,.52); glow(c,420,560,760,(1,.7,.35),.5*o)
def s_polite(c,t,u,d): closeup(c,t,u,look=(-.9,0),mouth='worry' if u*d<at('polite','good')-.1 else 'open' if u*d<at('polite','evening')+.7 else 'worry',mo=-.6,brow=.7,pr=18,mul=.42,bgx=900)
def s_bags(c,t,u,d):
    s=u*d; k=ease((s-.2)/1.6); CA(c,1.9+.25*u,365,530,t,3)
    def ins():
        hand(c,lerp(610,505,k),470,1.0,-1.25,fl=1.9,skin=PALE,mir=1,ink=9,spread=.16)
    lobby(c,t,ele=1,inside=lambda:(rect(c,190,300,330,590,(.03,.02,.04),.55),ins())); night_mul(c,.55); glow(c,960,500,700,(1,.6,.3),.35)
def s_bend(c,t,u,d):
    k=ease(u); CA(c,1.35,560,560,t); lobby(c,t,ele=1,inside=lambda:rect(c,190,300,330,590,(.05,.03,.05),.4),front_=None); bellhop(c,lerp(355,520,k),935,lerp(.44,.52,k),t,0,1,bend=lerp(.75,.12,ease((u-.35)/.6))); night_mul(c,.5); glow(c,300,500,800,(1,.7,.35),.4)
def s_uniform(c,t,u,d):
    s=u*d; a=at('uniform','arms')-.2; CA(c,lerp(1.5,1.12,ease((s-a)/.8)) if s>a else 1.5,700,lerp(330,560,ease((s-a)/.8)) if s>a else lerp(560,330,ease(s/a)),t); lobby(c,t,ele=1); bellhop(c,700,1000,.64,t,0,0); night_mul(c,.45); glow(c,300,500,900,(1,.7,.35),.4)
def s_wall(c,t,u,d): CA(c,2.3+.4*ease(u),700,170,t); lobby(c,t,ele=1); bellhop(c,700,1000,.64,t,0,0); night_mul(c,.5); glow(c,500,500,900,(1,.7,.35),.35)
def s_sixty(c,t,u,d):
    CA(c,1.0+.12*ease(u),960,520,t); rect(c,-300,-300,2600,1700,mix(WALL,INK,.5)); 
    for i in range(-3,28): brush(c,[(i*90,-200),(i*90,500),(i*90,1300)],12,mix(WALL,INK,.7),.6,t0=1,t1=1)
    shape(c,[(500,90),(1420,90),(1420,930),(500,930)],BR,14,sp=False); shape(c,[(540,130),(1380,130),(1380,890),(540,890)],WOOD,9,sp=False); Q=quad(c,[(580,170),(1340,170),(1340,760),(580,760)],(.62,.55,.42),8)
    with clip(c,Q):
        rect(c,580,560,760,300,(.42,.36,.28)); 
        for i,x in enumerate((700,860,1220)): body(c,x,560,.34,(.36,.31,.24),'uniform'); face(c,('guard','teen','driver')[i],x,400,.34,t=0,mouth='flat',look=(0,0))
        bellhop(c,1050,900,.46,0,0,0); full(c,(.86,.70,.48),MUL,.75)
    quad(c,[(780,790),(1140,790),(1140,866),(780,866)],BR,7); txt(c,'STAFF  1961',960,830,54,INK,TY); night_mul(c,.2)
def s_hang(c,t,u,d):
    s=u*d; b=at('hang','and')-.1; k=ease(s/b); CA(c,1.18+.3*ease((s-b)/1.0),1150,470,t)
    lobby(c,t,ele=1,k412=1 if s>b+1.0 else 0,person=lambda:(bellhop(c,lerp(640,1130,k),1010,.62,t,0,1 if k<1 else 0,arm=(1,250,lerp(-330,-1030,ease((s-b)/.7))) if s>b-.1 else None),sam(c,1430,420,.46,t,look=(-1,-.4),mouth='worry',brow=1,pr=14,blink=0,lit=1))); night_mul(c,.5); glow(c,1250,300,600,(1,.6,.3),.3)
def s_climb(c,t,u,d):
    s=u*d; b=at('climb','needle')-.3; nd=1
    for w,v in(('one',1),('two',2),('three',3),('on',4.15)): nd=lerp(nd,v,ease((s-at('climb',w)+.1)/.45))
    CA(c,lerp(1.4,2.7,ease((s-b+.4)/.7)),lerp(480,355,ease((s-b+.4)/.7)),lerp(560,270,ease((s-b+.4)/.7)),t); lobby(c,t,ele=1-ease((s-.6)/1.3),needle=nd,inside=lambda:bellhop(c,355,960,.44,t,0,0)); night_mul(c,.48)
def tag(c,t,u,name=1,x=1050,y=560):
    keyshape(c,x-520,y-60,3.0,BR,-.35,9,1); c.new_path(); brush(c,[(x-500,y-130),(x-400,y-190),(x-252,y-10)],10,INK); paper(c,x+20,y+10,640,400,.05,(.86,.72,.46)); ell(c,x-250,y-10,24,24,INK); txt(c,'412',x+30,y-60,190,INK,TY,rot=.05)
    if name: c.save(); c.translate(x-110,y+140); c.rotate(.05-.05); write(c,['Sam'],0,name,130,0,0,10,(.25,.25,.28)); c.restore()
def s_key(c,t,u,d): s=u*d; CA(c,1.0+.22*ease(u),lerp(900,1020,u),560,t); deskclose(c,t); gl(c,760,520,600,(1,.4,.15),.45+.1*math.sin(t*3)); tag(c,t,u,cl((s-at('key','pencil'))/1.0) or .001); night_mul(c,.3)
def s_home(c,t,u,d):
    s=u*d; b=at('home','hand')-.3
    CA(c,1.25+.12*u,lerp(200,40,u),560,t); lobby(c,t); X=lerp(420,130,ease(u*1.3)); backsam(c,X,560+(abs(math.sin(t*6))*10 if u<.7 else 0),.60,t)
    if s>b: limb(c,[(X-190,780),(X-260,700),(lerp(X-240,-190,ease((s-b)/.5)),620)],70,52,(.36,.25,.17),9); hand(c,lerp(X-240,-190,ease((s-b)/.5)),600,.62,-.3,skin=(.84,.62,.47),fl=.8)
    night_mul(c,.42)
def s_street(c,t,u,d):
    CA(c,1.25-.25*ease(u),1200,540,t); rect(c,-500,-400,3000,2000,(.012,.018,.03)); s=u*d; on=s>at('street','sign')-.3
    if on:
        shape(c,[(1392,300),(1500,300),(1500,740),(1392,740)],(.10,.05,.07),12,sp=False)
        for i,q in enumerate('HOTEL'): txt(c,q,1446,352+i*84,80,(1,.36,.26))
        gl(c,1446,520,620,(1,.2,.14),.55)
    backsam(c,700,640,.95,t); rain(c,t,150,.4)
def s_both(c,t,u,d):
    s=u*d; e=at('both','elevator')-.2; a=at('both','understood')-.3
    if s<a: CA(c,1.0,820,540,t); lobby(c,t,ele=ease((s-e)/1.0),ring=math.sin(t*3.6)>-.5); backsam(c,820,700,.62,t); night_mul(c,.5); glow(c,420,560,700,(1,.7,.35),.5*ease((s-e)/1.))
    else: closeup(c,t,u,look=(.95*math.sin((s-a)*2.6),.15),mouth='worry',brow=.9,pr=16,mul=.45,coat=1,bgx=900)
def s_gotin(c,t,u,d): CA(c,1.35+.2*u,420,560,t); lobby(c,t,ele=1-ease((u-.45)/.45),ring=math.sin(t*3.6)>-.5,inside=lambda:sam(c,355,560,.40,t,1,look=(0,0),mouth='worry',brow=.8,pr=18)); night_mul(c,.5); glow(c,420,560,700,(1,.7,.35),.5*(1-ease((u-.45)/.45)))
def s_panel(c,t,u,d): s=u*d; b=at('panel','fourth')-.5; k=ease((s-b)/.9); CA(c,1.0+.9*k,960,lerp(540,310,k),t); cab(c,t); panel(c,960,540,1.32,0,t); night_mul(c,.3); glow(c,960,100,900,(1,.75,.4),.3)
def s_press(c,t,u,d):
    s=u*d; b=at('press','didnt',1)-.1; on=ease((s-b)/.2)
    if s<b+1.0: CA(c,1.75+.15*u,960,330,t); cab(c,t); panel(c,960,540,1.32,on,t); night_mul(c,.42)
    else: CA(c,1.02+.06*u,960,540,t,6); cab(c,t); sam(c,760,520,1.0,t,1,look=(.8,-.5),mouth='worry',brow=1,pr=14,blink=0); panel(c,1500,480,.95,1,t); night_mul(c,.45); glow(c,1500,250,700,(1,.5,.2),.35)
def s_hall(c,t,u,d):
    s=u*d; b=at('hall','but')-.2
    if s<b: CA(c,1.0+.14*ease(s/b),960,500,t); hall(c,t); night_mul(c,.25)
    else: CA(c,1.0,960,540,t); hall(c,t); full(c,(.02,.05,.07),None,.3); CA(c,1.02,960,540,t); sam(c,960,500,1.1,t,1,look=(.6*math.sin(s*1.5),.0 if s<at('hall','own') else .8),mouth='worry',brow=.7,pr=18); night_mul(c,.42)
def s_doors(c,t,u,d): k=(u*4)%1; CA(c,1.0+.6*u+.0*k,960,500+abs(math.sin(t*4.2))*8,t); hall(c,t,phones=1); night_mul(c,.42)
def endhall(c,t,z,face_=0,op=1,s=.20,hy=0):
    hall(c,t); G=(lambda x,y,k:(960+(x-960)*k,470+(y-470)*k)); poly(c,[(1010,372),(1070,360),(1070,590),(1010,560)],(1,.78,.42),sp=False); gl(c,1040,470,260,(1,.75,.35),.6); shape(c,[(1070,360),(1104,350),(1104,606),(1070,592)],(.44,.22,.14),5,sp=False); bellhop(c,950,590,s,t,face_,0,arm=(1,560,-760))
def s_end(c,t,u,d): CA(c,1.0+1.0*ease(u),lerp(960,985,u),lerp(520,480,u),t); endhall(c,t,1); night_mul(c,.42)
def s_what(c,t,u,d): c.save(); CA(c,1.0,960,540,t); hall(c,t); c.restore(); full(c,(.02,.05,.07),None,.3); CA(c,1.0+.08*u,960,540,t); sam(c,960,510,1.2,t,1,look=(0,-.1),mouth='open' if u*d>at('what','whats')-.1 and u*d<at('what','inside')+.7 else 'worry',mo=-.6,brow=.8,pr=17); night_mul(c,.42)
def bhback(c,t,u,face_=0,z=1.0,rot=0):
    hall(c,t); full(c,(.02,.04,.06),None,.35); bellhop(c,960,1560,1.0,t,face_)
def s_shift(c,t,u,d): CA(c,1.35+.2*ease(u),960,190,t); bhback(c,t,u); night_mul(c,.45); glow(c,1700,400,900,(1,.7,.3),.35)
def s_turn(c,t,u,d):
    s=u*d; b=at('turn','turned'); k=cl((s-b)/1.6); CA(c,1.55+.1*u,960,190,t,3); hall(c,t); full(c,(.02,.04,.06),None,.35); w=math.cos(pi*ease(k)); c.save(); c.translate(960,0); c.scale(max(.12,abs(w)),1); c.translate(-960,0); bellhop(c,960,1560,1.0,t,0 if w>0 else .001 if k<.99 else .001); c.restore(); night_mul(c,.55); 
    if s>b+1.7: night_mul(c,.75)
def s_teeth(c,t,u,d):
    s=u*d; g=ease((s-at('teeth','smile')+.25)/1.6); e=ease((s-at('teeth','key')+.4)/1.0); CA(c,1.0+.10*u+.25*e,960,lerp(480,600,e),t,3+3*e); rect(c,-300,-300,2600,1700,(.05,.08,.10)); hatch(c,-200,-200,2100,1300,30,.9,10,INK,.6,ln=1200); hallg=0
    shape(c,[(560,900),(1360,900),(1600,1300),(320,1300)],RED,13); shape(c,[(820,840),(1100,840),(1130,960),(790,960)],BR,11); bell_face(c,960+math.sin(t*2)*4,500,1.32,t,g,.03*math.sin(t*1.7)); glow(c,1500,900,1100,(.9,.45,.18),.4); night_mul(c,.2)
def s_run(c,t,u,d):
    CA(c,1.0+1.7*ease(u),lerp(960,1035,u),lerp(520,470,u)+math.sin(t*14)*8,t,9); s=.20; endhall(c,t,1,1,1); speed(c,960,480,640,seed=int(t*10)); night_mul(c,.35)
def doorin(c,t,shake=0):
    rect(c,-300,-300,2600,1700,mix(WALL,INK,.4)); 
    for i in range(-3,28): brush(c,[(i*90,-200),(i*90,500),(i*90,1300)],12,mix(WALL,INK,.6),.6,t0=1,t1=1)
    j=math.sin(t*41)*shake*5; shape(c,[(600,-80),(1320,-80),(1320,1200),(600,1200)],(.24,.13,.10),14,sp=False); quad(c,[(650+j,-60),(1270+j,-60),(1270+j,1200),(650+j,1200)],(.44,.24,.15),10); 
    for y in(60,560): quad(c,[(730+j,y),(1190+j,y),(1190+j,y+400),(730+j,y+400)],(.36,.19,.12),8)
    ell(c,1216+j,560,40,40,INK); ell(c,1216+j,558,31,31,BR); limb(c,[(1216+j,558),(1170+j,558+shake*60*abs(math.sin(t*9))),(1120+j,562+shake*90*abs(math.sin(t*9)))],26,22,BR,8)
def s_slam(c,t,u,d): sh=1-ease((u*d-at('slam','stopped')+.2)/.5); CA(c,1.05,960,540,t,2+6*sh); doorin(c,t,sh); backsam(c,860,560,1.0,t); limb(c,[(1120,900),(1240,760),(1180,420)],110,76,(.36,.25,.17),11); hand(c,1180,370,1.1,.1,skin=(.84,.62,.47),mir=-1,ink=8); night_mul(c,.42)
def s_around(c,t,u,d): c.save(); CA(c,1.0,960,540,t); doorin(c,t,0); c.restore(); full(c,(.02,.05,.07),None,.2); CA(c,1.0+.08*u,960,540,t); k=ease((u-.35)/.3); sam(c,960,510,1.22,t,1,look=(lerp(-.9,0,k),0),mouth='worry',brow=.9,pr=lerp(20,13,k),blink=max(0,1-abs(u-.33)/.05)); night_mul(c,.4)
def s_lobby(c,t,u,d): CA(c,1.5-.5*ease(u),1060,540,t); lobby(c,t,nodoor=1); backsam(c,820,760,.60,t); warm(c,.3); night_mul(c,.32)
def s_same(c,t,u,d):
    s=u*d; P=[(0,1300,700,1.7),(at('same','lamp')-.35,1640,600,2.3),(at('same','coffee')-.35,1215,640,3.0),(at('same','clock')-.5,690,270,2.6)]
    for a,x,y,z in P:
        if s>=a: X=(x,y,z,a)
    CA(c,X[2]+.06*(s-X[3]),X[0],X[1],t); lobby(c,t,nodoor=1); warm(c,.2); night_mul(c,.28)
def s_nodoor(c,t,u,d): CA(c,1.25,lerp(-60,430,ease((u*d-at('nodoor','where')+.6)/1.4)),560,t); lobby(c,t,nodoor=1); night_mul(c,.42)
NM=['A. Pell','R. Hask','T. Moreau','J. Lind','E. Varga','M. Osei','D. Finch','H. Kroll']
def book(c,t,mine=0,old=1):
    shape(c,[(330,170),(960,120),(1590,170),(1640,960),(960,1010),(280,960)],(.30,.12,.11),14,sp=False); L=shape(c,[(370,190),(660,150),(955,185),(955,945),(660,915),(335,940)],(.92,.86,.68),9); R_=shape(c,[(965,185),(1260,150),(1550,190),(1585,940),(1260,915),(965,945)],(.94,.88,.70),9); brush(c,[(960,180),(963,560),(960,950)],22,INK,.35,t0=1,t1=1)
    for k in(0,1):
        X=400+k*600; txt(c,'NAME',X+80,232,40,(.4,.3,.2),TY); txt(c,'IN',X+330,232,40,(.4,.3,.2),TY); txt(c,'OUT',X+455,232,40,(.55,.14,.12),TY)
        for j in range(9): brush(c,[(X,310+j*72),(X+260,306+j*72),(X+520,310+j*72)],3,(.5,.45,.5),.6,t0=1,t1=1)
        for j in range(8 if k==0 else 7):
            c.select_font_face(HW); c.set_font_size(50); c.set_source_rgb(.14,.15,.28); c.move_to(X+6,302+j*72); c.show_text(NM[(j+k*3)%8] if k==0 else NM[(j*3+1)%8].replace('.','.')); c.move_to(X+318,302+j*72); c.show_text('3:07')
    X=1000
    c.select_font_face(HW); c.set_source_rgb(.14,.15,.28); c.set_font_size(54); c.move_to(X+6,302+7*72); c.show_text('W. Dorsey'); c.move_to(X+318,302+7*72); c.show_text('3:07')
    if mine: c.save(); write(c,['Sam          3:07'],0,mine,62,X+6,302+8*72,0,(.05,.06,.30)); c.restore()
def s_book(c,t,u,d): s=u*d; b=at('book','nobody')-.3; CA(c,lerp(1.0,1.45,ease((s-b)/.8)),lerp(960,1300,ease((s-b)/.8)),lerp(540,480,ease((s-b)/.8)),t); deskclose(c,t); book(c,t,0); glow(c,1500,100,1200,(.7,.5,.22),.45); night_mul(c,.2)
def s_names(c,t,u,d): s=u*d; CA(c,1.75+.35*ease(u),1230,800,t); deskclose(c,t); book(c,t,cl((s-at('names','under'))/1.8) or .001); glow(c,1500,100,1200,(.7,.5,.22),.4); night_mul(c,.25)
def s_one(c,t,u,d): CA(c,1.0+.25*ease(u),960,lerp(480,460,u),t); deskclose(c,t); board(c,t,single='FRONT DESK'); night_mul(c,.35)
def s_warn(c,t,u,d): closeup(c,t,u,look=(-.6,.5) if u<.3 else (0,0),mouth='worry',brow=.6,pr=20,mul=.4,coat=1,nodoor=1,bgx=600)
def s_nineteen(c,t,u,d): s=u*d; b=at('nineteen','clock')-.4; e=at('nineteen','so')-.1; (onphone(c,t,u,look=(.4,.3),mouth='worry',brow=.5,pr=20,mul=.42,coat=1,nodoor=1,bgx=600) if s<b or s>e else (CA(c,2.6,690,270,t),lobby(c,t,nodoor=1),night_mul(c,.4)))
def s_click(c,t,u,d): 
    CA(c,1.15+.1*u,1200,540,t); lobby(c,t,ele=0,up=1,person=lambda:(sam(c,1300,395,.46,t,look=(-.3,-.3),mouth='flat',blink=max(.4,blink(t))),recv(c,1430,437,.57,1.38),hand(c,1442,450,.51,-.9,fl=.62,skin=(.84,.62,.47),spread=.05))); warm(c,.4)
def splitv(c,t,u,scared=0,talk=0):
    for k in(0,1):
        c.save(); c.new_path(); P=[(-10,-10),(1010,-10),(900,1100),(-10,1100)] if k==0 else [(1030,-10),(1940,-10),(1940,1100),(920,1100)]
        c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.clip(); c.translate(-490 if k==0 else 480,0)
        rect(c,-600,-300,3200,1700,mix(WALL,INK,.55) if k==0 else mix(WALL,(1,.8,.5),.10)); [brush(c,[(i*90,-200),(i*90,500),(i*90,1300)],12,INK,.35,t0=1,t1=1) for i in range(-6,30)]
        x,y,s=960,520,1.0
        if k==0: sam(c,x,y,s,t,1,look=(.5,0),mouth='open' if talk and math.sin(t*14)>-.2 else 'worry',mo=-.5,brow=.9,pr=15,blink=0,tears=0)
        else: sam(c,x,y,s,t,0,look=(-.4,0),mouth='worry' if scared else 'flat',brow=.7*scared,pr=17 if scared else 24)
        hx,hy=x+300*s,y+70*s
        m=1 if k==0 else 1; recv(c,hx-20,hy+20,1.2,1.38); limb(c,[(hx+230,y+960),(hx+190,y+480),(hx+50,hy+110)],116,82,(.36,.25,.17) if k==0 else VEST,10); hand(c,hx+20,hy+40,1.1,-.9,fl=.62,skin=(.84,.62,.47),ink=8,spread=.05)
        rect(c,-600,-300,3200,1700,(.05,.12,.25) if k==0 else (.45,.28,.08),.28 if k==0 else .16); c.restore()
    brush(c,[(1022,-20),(966,540),(910,1100)],34,INK,t0=1,t1=1); brush(c,[(1020,-20),(964,540),(908,1100)],9,(.95,.90,.75),t0=1,t1=1)
def s_split(c,t,u,d): CA(c,1.0+.05*u,960,540,t); splitv(c,t,u,0,1); night_mul(c,.2)
def s_dont2(c,t,u,d): s_dont(c,t,u,d,'dont2')
def s_split2(c,t,u,d): CA(c,1.05+.08*u,1000,540,t); splitv(c,t,u,1,0); night_mul(c,.28)
def s_dead2(c,t,u,d): onphone(c,t,u,look=(0,.5),mouth='worry',brow=.4,mul=.5,coat=1,nodoor=1,bgx=600,blink=ease((u-.5)/.3)*.6)
def s_every(c,t,u,d):
    s=u*d; b=at('every','but')-.2
    if s<b: CA(c,1.0+.10*u,1100,540,t); lobby(c,t,nodoor=1,up=1,book=1,person=lambda:(sam(c,1300,395,.46,t,1,look=(-.2,.3),mouth='flat',brow=.2,blink=max(.3,blink(t))),recv(c,1430,437,.57,1.38),hand(c,1442,450,.51,-.9,fl=.62,skin=(.84,.62,.47),spread=.05))); night_mul(c,.4)
    else: CA(c,1.7+.2*u,420,560,t); lobby(c,t,ele=1-ease((s-b-.8)/1.2),inside=lambda:sam(c,355,560,.40,t,1,look=(0,0),mouth='worry',brow=.8,pr=18)); night_mul(c,.5)
def s_you(c,t,u,d): closeup(c,t,u,y=510,s=1.3,look=(0,0),mouth='open' if u*d<d-1.9 and math.sin(t*13)>.1 else 'worry',mo=-.75,brow=.4,pr=22,mul=.42,coat=1,nodoor=1,bgx=1250,z1=1.16)
def s_last(c,t,u,d):
    s=u*d; b=at('last','anymore')+.9
    if s<b:
        k=ease((s-.3)/b); CA(c,1.0+.05*k,960,540,t); c.save(); CA(c,1.7,1250,430,t); lobby(c,t,nodoor=1,coffee=0); c.restore(); full(c,(.02,.04,.06),None,.5)
        bellhop(c,1360,1500,.95,t,0); sam(c,800,540,1.12,t,1,look=(lerp(0,.9,ease((s-at('last','calling'))/.5)),0),mouth='worry',brow=1,pr=14,blink=0); night_mul(c,.5)
    else:
        q=s-b; f=0 if q<.18 else 1 if q<.30 else .08 if q<.42 else .92+.08*math.sin(q*41); CA(c,1.05+.35*ease(q/2.6),960,540,t,6); rect(c,-300,-300,2600,1700,(.05,.08,.10)); hatch(c,-200,-200,2100,1300,30,.9,10,INK,.6,ln=1200)
        shape(c,[(560,900),(1360,900),(1600,1300),(320,1300)],RED,13); shape(c,[(820,840),(1100,840),(1130,960),(790,960)],BR,11); bell_face(c,960,500,1.36,t,1.05,.05*math.sin(q*2)); recv(c,1330,600,1.55,1.36); hand(c,1390,640,1.5,-.95,fl=1.35,skin=PALE,mir=1,ink=11,spread=.10); glow(c,400,900,1100,(.9,.35,.15),.45); full(c,(.01,.015,.02),None,1-f)
F={k[2:]:v for k,v in list(globals().items()) if k.startswith('s_') and callable(v)}
