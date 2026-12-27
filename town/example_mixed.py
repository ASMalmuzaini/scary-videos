"""Episodes 09-13 (daylight cinematic, objects with faces, animals, library, sea). python3 example_mixed.py"""
import json,random
def save(d,e): json.dump(e,open(f'/home/claude/scary-videos/episodes/{d}/episode.json','w'),indent=1,ensure_ascii=False)
def A(who,x=0,z=0,**k): return dict(who=who,x=x,z=z,**k)
def K(t,**k): return dict(t=t,**k)
def S(line,set,cam,actors=(),props=(),**k): return dict(line=line,set=set,cam=cam,actors=list(actors),props=list(props),**{'time':'day',**k})
def C(p,l,p2=None,l2=None,**k):
    d=dict(p=p,l=l,**k)
    if p2:d['p2']=p2
    if l2:d['l2']=l2
    return d
def P(type,x=0,z=0,**k): return dict(type=type,x=x,z=z,**k)
def F(face,y,z,s=.7,x=0): return dict(face=face,y=y,z=z,s=s,x=x)
def part(s,a=None,b=None):
    if a is not None:s['from']=a
    if b is not None:s['to']=b
    return s
def H(text,**k): return dict(dict(text=text,x=.5,y=.17,size=92),**k)
# ================ 09 furniture
cast=dict(me=dict(skin='#c98d63',shirt='#e9a23b',pants='#3a5a6b',hair='bob',hairColor='#3a2018',glasses=True),
 frank=dict(skin='#eebf9a',shirt='#7f9ccb',stripe='#e8eef8',pants='#7f9ccb',hair='bald',hairColor='#8b8b8b',mustache=True,shoes='#c8a27a'),
 nb=dict(skin='#8d5a3b',shirt='#6fae7a',pants='#4a3b57',hair='afro',hairColor='#1f1512'),
 dent=dict(skin='#d9a074',shirt='#f4f8fb',pants='#cfe3ea',hair='bun',hairColor='#5b3218',glasses=True))
CH=lambda f,x=0,z=0,**k:P('chair',x,z,f=F(f,1.3,-.25,.72),**k)
CO=lambda f,x=0,z=0,**k:P('couch',x,z,f=F(f,1.3,-.235,.85),**k)
FR=lambda f,x=0,z=0,**k:P('fridge',x,z,f=F(f,1.35,.515,.95),**k)
TA=lambda f,x=0,z=0,**k:P('table',x,z,f=F(f,.74,.56,.62),**k)
kit=dict(wall='#f0c987',floor='#a8714a',rug='#3f7d8c')
lines=[['a',"I live in a town where your furniture can quit.",.30],
['b',"Be rude to a chair? It packs a bag, and leaves.",.35],
['c',"My neighbor's couch left him. For a dentist.",.40],
['d',"So here, everyone is very polite.",.25],
['e',"Good morning, table. You look strong today.",.40],
['f',"Except my uncle Frank. He kicked the fridge.",.45],
['g',"That night, he heard little footsteps.",.50],
['h',"By morning, the whole house was empty. Even the door had left.",.45],
['i',"Frank sat down, patted the floor, and said: well, at least I still have you.",.55],
['j',"The floor said nothing.",.65],
['k',"It was already packed.",2.4,.9]]
sh=[S(0,'street',C([.4,2.4,9.4],[0,1.4,1],[0,2.0,8.2],[0,1.3,1]),[A('me',-1.15,1.6,ry=.35,face='happy',anim='talk',talk=1)],
  [CH('angry',z=2.2,ry=1.0,wad=.13,keys=[K(0,x=-.1,lin=1),K(1,x=1.3,lin=1)]),P('suitcase',z=2.75,ry=1.0,wad=.08,keys=[K(0,x=.25,y=.25,lin=1),K(1,x=1.65,y=.25,lin=1)])]),
 part(S(1,'room',C([-.3,2.0,5.6],[0,1.35,0],[0,1.8,4.7],[.1,1.25,0]),[A('nb',-1.0,-.1,ry=.8,face='angry',anim='point',talk=1)],[CH('sad',.85,0,ry=-.45,keys=[K(0,face='flat'),K(.35,face='sad'),K(.75,face='angry')])],
   hud=[H('UGLY CHAIR!',size=100,bg='#fff',color='#d62839',rot=-.04,t1=.95)],wall='#c98f7a',floor='#8a5f3c'),b=.40),
 part(S(1,'room',C([.6,1.8,5.6],[0,1.2,0],[.2,1.7,4.8],[.1,1.2,0]),[A('nb',-1.3,-.9,ry=.7,face='shock')],[P('door',2.0,-2.8),CH('angry',z=.3,ry=.9,wad=.12,keys=[K(0,x=-.6,lin=1),K(1,x=1.6,lin=1)]),P('suitcase',z=.95,ry=.9,wad=.1,keys=[K(0,x=-.2,y=.3,lin=1),K(1,x=2.0,y=.3,lin=1)])],window=False,wall='#c98f7a',floor='#8a5f3c'),a=.40),
 part(S(2,'street',C([0,2,9.2],[0,1.2,1],[0,1.9,8.2],[0,1.2,1]),[A('nb',-1.2,2.0,ry=.9,face='cry',anim='sad')],[CO('bored',ry=.75,z=1.5,wad=.06,keys=[K(0,x=.4,lin=1),K(1,x=1.3,lin=1)])],time='sunset'),b=.62),
 part(S(2,'room',C([0,1.9,5.6],[0,1.25,0],[0,1.75,4.6],[0,1.25,0]),[A('dent',-1.25,.2,ry=.7,face='love',anim='idle')],[CO('love',.55,-.3,ry=-.2),P('heart',.0,.3,y=2.55,s=.36,bob=.1,spin=1.2),P('sign',0,-2.8,text='DENTIST',w=2.6,h=.8,y=4.1,bg='#e8fbff',bd='#2a9d8f',color='#2a9d8f')],window=False,wall='#a9d9dc',floor='#dfe9ea',rug='#5fb3b3'),a=.62),
 S(3,'plaza',C([-1.2,2.3,8.8],[0,1.3,1],[.8,2.1,8.3],[0,1.3,1]),[A('nb',-1.45,1.8,ry=1.0,face='smile',anim='wave'),A('dent',1.75,.9,ry=-.7,face='happy',anim='wave')],[CH('happy',-.25,1.7,ry=-.3,color='#d1495b'),P('flamp',.65,1.6,f=F('smile',2.0,.44,.42),ry=-.1)]),
 S(4,'room',C([.9,1.9,5.0],[0,1.25,0],[.5,1.7,4.0],[0,1.15,0]),[A('me',-1.05,-.35,ry=.75,face='love',anim='talk',talk=1)],[TA('happy',.55,.2,ry=-.2,keys=[K(0,face='flat'),K(.45,face='love'),K(1,face='love')]),P('jar',.75,.1,y=1.09,n=0,s=.5)],**kit),
 part(S(5,'room',C([0,2,5.4],[0,1.4,0],[0,1.9,4.4],[-.1,1.55,0]),[A('frank',-.7,.2,ry=.25,face='angry')],[FR('flat',1.05,-1.0,ry=-.35),TA('worry',-1.7,-2.0),],wall='#9fb48a',floor='#8a5f3c',rug='#7d2b35',window=False),b=.42),
 part(S(5,'room',C([-.7,1.7,5.0],[.1,1.25,0],[-.4,1.6,4.3],[.2,1.3,0]),[A('frank',-.95,.1,ry=1.3,face='angry',keys=[K(0,x=-1.15,rz=0),K(.35,x=-1.2,rx=-.1),K(.5,x=-.65,rx=-.35),K(.8,x=-1.0,rx=0)],anim='run')],[FR('angry',.85,-.1,ry=-.45,keys=[K(0,face='flat',rz=0),K(.49,face='flat',rz=0),K(.52,face='shock',rz=-.12),K(.7,face='angry',rz=0)])],wall='#9fb48a',floor='#8a5f3c',rug='#7d2b35',window=False,hud=[H('BONK!',size=150,color='#ffd84d',t0=.5,rot=-.1)]),a=.42),
 part(S(6,'room',C([1.9,2.8,4.6],[0,.8,-.2],[1.6,2.5,4.0],[0,.9,-.4]),[A('frank',0,-.75,y=.45,face='shock',anim='sleep',s=.95)],[P('bed',color='#6b4d7a'),P('blanket',color='#6b4d7a')],wall='#4b5578',floor='#4a3530',rug='#2f3a57',time='night',ambI=1.3,lights=[dict(x=1.4,y=2.2,z=1.8,i=9,color='#ffbd74')]),b=.42),
 part(S(6,'hallway',C([0,1.1,3.8],[0,.95,-4],[0,1.3,3.2],[0,1.0,-4]),[],[CH('smug',-.75,0,wad=.12,ry=.3,keys=[K(0,z=-6,lin=1),K(1,z=-1.6,lin=1)]),P('flamp',.75,0,wad=.1,ph=1,f=F('smug',2.0,.44,.42),keys=[K(0,z=-7,lin=1),K(1,z=-2.4,lin=1)]),TA('smug',-.4,0,wad=.07,ph=2,keys=[K(0,z=-9.5,lin=1),K(1,z=-4.6,lin=1)]),FR('angry',.5,0,wad=.06,ph=3,keys=[K(0,z=-11,lin=1),K(1,z=-6.4,lin=1)]),P('suitcase',.1,0,wad=.12,keys=[K(0,z=-5.4,lin=1),K(1,z=-1.0,lin=1)])],time='night',ambI=1.7,lights=[dict(x=0,y=2.8,z=1.5,i=14,d=10,color='#ffbd74'),dict(x=0,y=3,z=-6,i=16,d=11,color='#9fc4ff')]),a=.42),
 part(S(7,'room',C([0,2.4,6.4],[0,1.3,0],[0,2.1,7.4],[0,1.3,0]),[A('frank',0,-.4,face='shock',keys=[K(0,ry=-.7),K(.5,ry=.7),K(1,ry=0)])],[],wall='#9fb48a',floor='#8a5f3c',rug='#8a5f3c'),b=.55),
 part(S(7,'street',C([0,2.0,7.4],[0,1.35,0],[0,1.9,6.2],[0,1.35,0]),[A('frank',-1.5,-.55,ry=.9,face='worry')],[P('boxes',.5,-1.5,list=[[0,1.9,0,5.2,3.8,.1,'#e6cfa0'],[-.35,1.45,.06,1.5,2.75,.06,'#2a2028']]),P('door',z=.9,color='#b5472f',f=F('smug',1.9,.15,.8),ry=.55,wad=.07,keys=[K(0,x=.1,lin=1),K(1,x=1.45,lin=1)]),P('boxes',z=.98,ry=.55,wad=.07,list=[[-.35,.07,.1,.22,.14,.34,'#d62839'],[.35,.07,.1,.22,.14,.34,'#d62839']],keys=[K(0,x=.1,lin=1),K(1,x=1.45,lin=1)])]),a=.55),
 part(S(8,'room',C([1.0,1.7,4.6],[0,.95,0],[.6,1.5,4.0],[0,.9,0]),[A('frank',0,.3,ry=.2,face='sad',anim='sit')],[],wall='#9fb48a',floor='#8a5f3c',rug='#8a5f3c'),b=.50),
 part(S(8,'room',C([.3,1.6,3.3],[0,1.1,0],[.2,1.5,2.7],[0,1.15,0]),[A('frank',0,.3,ry=.1,face='smile',anim='sit',talk=1)],[],wall='#9fb48a',floor='#8a5f3c',rug='#8a5f3c'),a=.50),
 S(9,'room',C([0,5.0,3.6],[0,.1,.75],[0,4.4,3.3],[0,.1,.8]),[A('frank',0,-.75,ry=0,face='worry',anim='sit',keys=[K(0,face='smile'),K(.5,face='worry')])],[P('boxes',0,1.15,list=[[0,.04,-.75+i*.3,8,.03,.02,'#5e3d28'] for i in range(8)],f=dict(face='flat',y=.075,z=.001,s=1.5,rx=-1.5708),keys=[K(0,face='flat'),K(.55,face='smug')])],wall='#9fb48a',floor='#8a5f3c',rug='#8a5f3c'),
 part(S(10,'void',C([.2,2.6,7.4],[.2,.9,0],[.2,2.4,6.8],[.2,.8,0]),[A('frank',-.3,-.3,ry=.2,face='shock',anim='sit',y=.1,keys=[K(0,y=.1,anim='sit',face='worry'),K(.34,y=.1,anim='panic',face='shock'),K(.45,y=.35),K(.8,y=-6)])],
   [P('wall',0,-2.4,color='#9fb48a',w=12,h=14),P('boxes',keys=[K(0,x=0,z=0,y=0),K(.3,x=.25,y=.02),K(.62,x=7.5,y=.25,lin=1)],wad=.012,list=[[0,-.08,0,4.2,.2,3.4,'#8a5f3c',.02],[0,.025,.6,4.2,.012,.03,'#5e3d28'],[0,.025,-.2,4.2,.012,.03,'#5e3d28'],[0,.025,-1.0,4.2,.012,.03,'#5e3d28']],f=F('smug',-.05,1.72,.01)),
    P('suitcase',0,1.9,y=.05,s=1.5,wad=.05,keys=[K(0,x=1.35),K(.3,x=1.6),K(.62,x=8.8,lin=1)])],floor='#1a1420',fogD=.0,hud=[]),b=.62),
 part(S(10,'void',C([0,2.6,7.4],[0,.9,0],[0,2.4,6.4],[0,.95,0]),[A('frank',-.5,-.1,y=-1.15,face='bored',anim='idle')],[P('wall',0,-2.4,color='#9fb48a',w=12,h=14),P('boxes',0,.75,list=[[0,-.55,0,6,1.2,.9,'#3a2a22',.01],[0,.03,0,6,.05,.9,'#8a5f3c']]),P('sign',.85,.9,text='I QUIT\n- floor',w=1.4,h=.92,y=1.45,post=1.0,rz=-.06)],floor='#1a1420',fogD=0),a=.62)]
save('09-furniture-can-quit',dict(title='In This Town, Your Furniture Can Quit',voice='bm_george',speed=1.0,cine=True,cast=cast,lines=lines,shots=sh,
 sfx=[[0,.1,'patter'],[1,.42,'patter'],[1,.38,'gasp'],[2,.1,'sad'],[2,.64,'heart'],[4,.5,'ding'],[5,.71,'bonk'],[5,.74,'clang'],[6,.35,'patter'],[6,.7,'patter'],[7,.02,'boom'],[7,.56,'patter'],[9,.3,'beat'],[10,.2,'swoosh'],[10,.32,'fall'],[10,.55,'clunk'],[10,.68,'end']]))
# ================ 10 baby mayor
cast=dict(me=dict(skin='#8d5a3b',shirt='#35a7b8',pants='#3a3f5a',hair='afro',hairColor='#1f1512'),
 baby=dict(skin='#f0c4a0',shirt='#fdf6e3',pants='#fdf6e3',shoes='#f0c4a0',hair='none',hat='tophat',sash='#d62839',pacifier=True,big=.62),
 bald=dict(skin='#f0c4a0',shirt='#fdf6e3',pants='#fdf6e3',shoes='#f0c4a0',hair='none',hat='tophat',sash='#d62839',big=.62),
 retired=dict(skin='#f0c4a0',shirt='#ff9f43',stripe='#fff',pants='#35a7b8',shoes='#f0c4a0',hair='none',shades=True,big=.7),
 t1=dict(skin='#b97a50',shirt='#7ec4ff',pants='#7ec4ff',shoes='#b97a50',hair='none',hat='tophat',hatBand='#2563eb',sash='#2563eb',big=.62),
 t2=dict(skin='#b97a50',shirt='#ffc2d4',pants='#ffc2d4',shoes='#b97a50',hair='none',hat='tophat',hatBand='#d6336c',sash='#d6336c',big=.62),
 girl=dict(skin='#c98d63',shirt='#ff6fa3',pants='#8e5bd0',hair='long',hairColor='#5b2f18',hat='crown',dress=True,big=.74),
 sec=dict(skin='#e8b48c',shirt='#3d4a6b',pants='#2b2d42',hair='bun',hairColor='#7a3b1d',glasses=True,tie='#d62839'),
 old=dict(skin='#e8b48c',shirt='#7a8f5a',pants='#6b5a44',hair='bald',hairColor='#ddd',beard=True),
 lady=dict(skin='#b97a50',shirt='#e5b93c',pants='#5a3b57',hair='bob',hairColor='#20130d',dress=True))
off=dict(wall='#5a7a8c',floor='#6b4a33',rug='#a8323e')
crowd=[A('sec',-1.8,2.6,ry=3.0,id='c1'),A('old',-.6,3.0,ry=3.14,id='c2'),A('me',.7,2.8,ry=3.14,id='c3'),A('lady',1.9,2.5,ry=3.3,id='c4')]
def cr(f,an='idle',**k): return [dict(a,face=f,anim=an,ph=i*.7,**k) for i,a in enumerate(crowd)]
lines=[['a',"I live in a town where the youngest person is always the mayor.",.30],
['b',"Our last mayor was four. She painted the bank pink, and outlawed broccoli.",.35],
['c',"Then a new baby was born. Nine days old. Zero experience.",.40],
['d',"At his first meeting, we asked him about taxes.",.25],
['e',"He threw up on them. Best decision in years.",.45],
['f',"His first law? Everybody wakes up at three a.m.",.40],
['g',"Nobody complains. He complains louder.",.40],
['h',"But yesterday, the lady next door had twins.",.40],
['i',"So now, we have two mayors. And they already hate each other.",.45],
['j',"And the old mayor? He retired.",.45],
['k',"At ten days old.",2.2,.9]]
sh=[S(0,'plaza',C([0,4.3,7.4],[0,1.7,-2.4],[0,3.2,1.6],[0,1.85,-2.6]),[A('baby',0,-2.6,y=.7,face='smile',anim='wave')]+[dict(a,z=-1.5,x=x) for a,x in((cr('happy','cheer')[0],-1.75),(cr('happy','cheer')[3],1.75))],[P('sign',0,-3.6,text='MAYOR',w=2.6,h=.8,y=3.3,bg='#8c1c2c',bd='#ffd84d',color='#ffd84d')],shadowSize=12),
 part(S(1,'street',C([0,2.1,8.0],[0,1.6,0],[0,2.0,6.8],[0,1.6,0]),[A('girl',-.9,2.0,ry=.35,face='laugh',anim='cheer')],[P('boxes',.5,-.9,list=[[0,1.9,0,4.4,3.8,.8,'#ff86b8'],[0,3.95,0,4.8,.35,1.1,'#ff5c9d'],[-1.5,1.6,.5,.35,3.2,.35,'#fff'],[1.5,1.6,.5,.35,3.2,.35,'#fff'],[-.5,1.6,.5,.35,3.2,.35,'#fff'],[.5,1.6,.5,.35,3.2,.35,'#fff'],[0,1.1,.42,.9,2.2,.05,'#c2347a']]),P('label',.5,.05,text='BANK',y=3.42,w=1.9,h=.5,color='#fff'),P('boxes',1.15,2.0,list=[[0,.4,0,.5,.8,.5,'#ff5c9d',.08],[0,.82,0,.55,.08,.55,'#d7dde6']])]),b=.60),
 part(S(1,'room',C([0,1.7,4.6],[0,1.35,0],[0,1.65,3.9],[0,1.35,0]),[],[P('boxes',0,-.6,list=[[0,.4,0,1.6,.8,.9,'#6b4a33']]),P('broccoli',0,-.5,y=.8,s=1.35,f=F('cry',.62,.40,.5)),P('boxes',0,.15,list=[[i*.32,1.5,0,.07,3.4,.07,'#aab2bd'] for i in range(-6,7)]),P('sign',0,.3,text='GUILTY',w=1.5,h=.5,y=2.6,bg='#d62839',bd='#fff',color='#fff',rz=.05)],window=False,wall='#6d7686',floor='#4b4f5a',rug='#4b4f5a'),a=.60),
 part(S(2,'room',C([.9,2.4,5.0],[0,1.35,0],[.3,2.1,3.7],[0,1.4,0]),[A('baby',0,-.05,y=.9,face='smile',anim='idle',keys=[K(0,face='sleep'),K(.4,face='smile')]),A('sec',-1.5,-1.0,ry=.6,face='love')],[P('crib',0,0),P('sign',0,-2.7,text="IT'S A MAYOR!",w=2.9,h=.85,y=3.55,bg='#fff3d6',bd='#e8b45a',color='#c0563b')],window=False,wall='#a9cbb7',floor='#b98a5e',rug='#f0dcb4'),b=.52),
 part(S(2,'room',C([0,1.9,3.4],[0,1.75,0],[0,1.85,2.6],[0,1.8,0]),[A('baby',0,-.2,y=.9,face='shock')],[P('crib',0,-.2)],window=False,wall='#a9cbb7',floor='#b98a5e',rug='#f0dcb4',hud=[H('AGE: 9 DAYS\nEXPERIENCE: 0',size=88,bg='#ffd84d',color='#1d1a24',y=.16,rot=-.03,t0=.15)]),a=.52),
 S(3,'room',C([-.3,2.3,5.4],[0,1.5,0],[0,2.0,4.3],[0,1.45,0]),[A('baby',0,-1.0,y=.78,face='flat',anim='idle'),A('sec',-1.35,-.2,ry=.9,face='worry',anim='talk',talk=1),A('old',1.4,-.3,ry=-.9,face='worry')],[P('desk',0,0,color='#6b3f26',s=1.12),P('boxes',.0,.1,y=1.12,list=[[0,.06,0,.75,.1,.5,'#fff'],[.04,.16,.02,.75,.08,.5,'#f3f3ea'],[-.03,.24,0,.75,.08,.5,'#fff']]),P('label',0,.37,text='TAXES',y=1.28,w=.7,h=.22,color='#d62839')],**off),
 part(S(4,'room',C([0,2.0,3.6],[0,1.6,0],[0,1.95,3.1],[0,1.55,0]),[A('bald',0,-.95,y=.78,face='shock',keys=[K(0,face='shock',rx=0),K(.3,rx=-.12),K(.45,rx=.25,face='shock'),K(.7,rx=0,face='smile')])],[P('desk',0,0,color='#6b3f26',s=1.12),P('boxes',.0,.1,y=1.12,list=[[0,.06,0,.75,.1,.5,'#fff'],[.04,.16,.02,.75,.08,.5,'#f3f3ea'],[-.03,.24,0,.75,.08,.5,'#fff']]),P('boxes',0,.12,y=1.42,list=[[0,.0,0,.6,.05,.42,'#dff0b8',.02],[.2,-.08,.24,.13,.24,.05,'#dff0b8',.02],[-.12,-.06,.24,.1,.16,.05,'#dff0b8',.02]],keys=[K(0,vis=0),K(.45,vis=1)])],hud=[H('BLEH!',size=140,color='#dff0b8',t0=.45,rot=.08,y=.18)],**off),b=.47),
 part(S(4,'plaza',C([0,2.4,9.0],[0,1.4,1.5],[0,2.0,7.8],[0,1.4,1.5]),[A('sec',-1.5,1.6,ry=.2,face='laugh',anim='cheer'),A('old',0,1.2,face='laugh',anim='dance'),A('lady',1.5,1.6,ry=-.2,face='laugh',anim='cheer',ph=1)],[],hud=[H('NO MORE TAXES!',size=88,bg='#2a9d8f',rot=-.03)]),a=.47),
 S(5,'night',C([0,2.6,9.0],[0,1.5,0],[0,2.3,7.2],[0,1.5,0]),[A('me',-1.35,1.6,ry=.3,face='bored',anim='idle'),A('sec',0,1.2,face='bored',anim='idle',ph=1),A('old',1.35,1.7,ry=-.3,face='sleep',anim='idle',ph=2)],[],time='night',ambI=1.9,moon=1.7,lights=[dict(x=0,y=3.5,z=4,i=16,d=12,color='#ffcf8a')],hud=[H('3:00 AM',size=140,bg='#14182e',color='#ff5a4a',y=.18)]),
 S(6,'room',C([0,1.9,3.9],[0,1.7,0],[0,1.85,2.4],[0,1.85,0]),[A('bald',0,-.2,y=.9,face='laugh',keys=[K(0,face='flat',anim='idle'),K(.42,face='cry',anim='panic')],talk=1)],[P('crib',0,-.2)],window=False,wall='#3f5670',floor='#4a3530',rug='#2f3a57',time='night',ambI=1.5,lights=[dict(x=.8,y=2.5,z=1.9,i=8,d=9,color='#ffc98a')],hud=[H('WAAAAH!',size=150,color='#ffd84d',t0=.45,rot=-.07,y=.16)]),
 S(7,'room',C([-.6,2.3,5.2],[0,1.4,0],[0,2.1,4.1],[0,1.45,0]),[A('t1',-.45,-.05,y=.9,face='smile'),A('t2',.45,-.05,y=.9,face='smile',ph=.4),A('lady',-1.6,-1.0,ry=.7,face='happy'),A('me',1.6,-1.0,ry=-.7,face='shock')],[P('crib',0,0,color='#d1495b')],wall='#e2b8a0',floor='#a8714a',rug='#7a9e9f'),
 part(S(8,'plaza',C([0,2.6,2.4],[0,2.0,-3],[0,2.4,1.4],[0,1.95,-3]),[A('t1',-.85,-3.2,y=1.25,ry=.3,face='smile',anim='wave'),A('t2',.85,-3.2,y=1.25,ry=-.3,face='smile',anim='wave',ph=.5)],[P('podium',-.85,-2.7,y=.7),P('podium',.85,-2.7,y=.7)],hud=[H('DEBATE NIGHT',size=88,bg='#8c1c2c',color='#ffd84d')]),b=.50),
 part(S(8,'plaza',C([0,2.4,.9],[0,2.0,-3],[0,2.3,.3],[0,2.05,-3],shake=.012),[A('t1',-.6,-3.2,y=1.25,ry=1.0,face='angry',anim='point',keys=[K(0,anim='point'),K(.5,anim='panic')],talk=1),A('t2',.6,-3.2,y=1.25,ry=-1.0,face='angry',anim='panic',ph=.5,talk=1)],[P('podium',-.85,-2.6,y=.7,s=.95),P('podium',.85,-2.6,y=.7,s=.95),P('boxes',0,-3.0,list=[[0,0,0,.12,.42,.12,'#fff',.05],[0,.24,0,.1,.12,.1,'#ff9f43',.04]],keys=[K(0,x=-.6,y=2.9,rz=0,lin=1),K(.5,x=.1,y=3.35,rz=5,lin=1),K(1,x=.7,y=2.5,rz=10,lin=1)])]),a=.50),
 S(9,'void',C([1.2,2.0,6.6],[0,1.3,0],[.6,1.8,5.4],[0,1.25,0]),[A('retired',0,-.1,y=.62,ry=.15,face='smug',anim='sit',keys=[K(0,rx=-.3)])],
   [P('boxes',0,0,list=[[0,.45,.35,1.0,.12,1.7,'#fff',.04],[-.45,.2,.9,.1,.45,.1,'#8a5a36'],[.45,.2,.9,.1,.45,.1,'#8a5a36'],[-.45,.2,-.3,.1,.45,.1,'#8a5a36'],[.45,.2,-.3,.1,.45,.1,'#8a5a36']]),P('boxes',0,-.55,rx=-.45,y=.5,list=[[0,.55,0,1.0,1.3,.12,'#35a7b8',.04]]),
    P('cyl',1.35,-.9,r=.05,h=3.6,y=1.8,color='#fff'),P('cone',1.35,-.9,r=1.7,h=.8,y=3.6,n=10,color='#e4572e'),P('water',0,-25,w=90,d=36,y=.14,amp=.045,a=1,color='#2aa7c0'),P('boxes',-1.1,.4,list=[[0,.3,0,.5,.6,.5,'#8a5a36'],[0,.78,0,.17,.36,.17,'#fff',.06],[0,1.0,0,.13,.12,.13,'#ff9f43',.04]])],floor='#e8cf9a',fogD=.006,bg=['#4db4e8','#d8f2f6']),
 S(10,'void',C([.35,1.75,3.4],[0,1.45,0],[.25,1.7,2.7],[0,1.5,0]),[A('retired',0,-.1,y=.62,ry=.15,face='smug',anim='sit',keys=[K(0,rx=-.3,anim='sit'),K(.5,rx=-.3,anim='wave')])],
   [P('boxes',0,-.55,rx=-.45,y=.5,list=[[0,.55,0,1.0,1.3,.12,'#35a7b8',.04]]),P('water',0,-25,w=90,d=36,y=.14,amp=.045,a=1,color='#2aa7c0'),P('cyl',1.35,-.9,r=.05,h=3.6,y=1.8,color='#fff'),P('cone',1.35,-.9,r=1.7,h=.8,y=3.6,n=10,color='#e4572e')],floor='#e8cf9a',fogD=.006,bg=['#4db4e8','#d8f2f6'],hud=[H('RETIRED\nAGE 10 DAYS',size=92,bg='#ffd84d',color='#1d1a24',y=.17,rot=-.03,t0=.12)])]
save('10-the-mayor-is-nine-days-old',dict(title='In This Town, the Mayor Is 9 Days Old',voice='am_puck',speed=1.02,cine=True,cast=cast,lines=lines,shots=sh,
 sfx=[[0,.45,'cheer'],[1,.1,'pop'],[1,.62,'clang'],[2,.15,'ding'],[3,.6,'sneak'],[4,.2,'splat'],[4,.5,'cheer'],[5,.5,'ring'],[6,.45,'waah'],[7,.6,'gasp'],[8,.1,'cheer'],[8,.55,'waah'],[9,.1,'waves'],[10,.12,'pop'],[10,.7,'end']]))
# ================ 11 library
cast=dict(me=dict(skin='#c98d63',shirt='#b5533c',pants='#3b4a5e',hair='long',hairColor='#2a1812'),
 kid=dict(skin='#c98d63',shirt='#f2b134',pants='#3f7d8c',hair='bob',hairColor='#2a1812',big=.66),
 gp=dict(skin='#b97a50',shirt='#5f7d5a',pants='#5a4636',hair='bald',hairColor='#e4e0d8',mustache=True,glasses=True),
 gpy=dict(skin='#b97a50',shirt='#5f7d5a',pants='#5a4636',hair='short',hairColor='#6b5a50',mustache=True,glasses=True),
 lib=dict(skin='#eebf9a',shirt='#4b3b63',pants='#2f2740',hair='bun',hairColor='#b9b4c4',glasses=True,dress=True),
 man=dict(skin='#8d5a3b',shirt='#3f6f9e',pants='#2b2d42',hair='afro',hairColor='#1f1512'))
gproom=dict(wall='#b98a62',floor='#6e4a32',rug='#7a3b3b',time='sunset')
arm=P('boxes',0,0,list=[[0,.42,0,1.5,.55,1.2,'#7d3f3a',.12],[0,1.15,-.5,1.5,1.5,.35,'#7d3f3a',.14],[-.78,.75,0,.32,.6,1.2,'#6b332f',.12],[.78,.75,0,.32,.6,1.2,'#6b332f',.12]])
lines=[['a',"I live in a town where the library doesn't lend books. It lends memories.",.40],
['b',"Your first snow. A day at the sea. Every jar is a day that somebody lived.",.45],
['c',"My grandpa was losing his. First the keys. Then the street. Then my name.",.60],
['d',"So I took a whole shelf, and filled it with every day I ever spent with him.",.45],
['e',"I brought him one small jar. He opened it.",.70],
['f',"I was five. He was teaching me to ride a bike. And I was falling.",.60],
['g',"Grandpa looked up at me, and said: I caught you.",.80],
['h',"And then, he said my name.",.80],
['i',"The library called. My jars are nine years overdue.",.45],
['j',"I told them: he's still using them.",2.6,.88]]
bikeset=dict(time='sunset')
sh=[S(0,'library',C([0,2.2,9.4],[0,2.0,-8],[0,2.0,5.0],[0,2.0,-8]),[A('me',.0,1.2,ry=3.14,face='smile',anim='walk',keys=[K(0,z=2.6,lin=1),K(1,z=-.6,lin=1)]),A('lib',-.95,-3.4,ry=.5,face='smile')],[],time='night',ambI=1.35,moon=.5,fogD=.02,fogColor='#3a2418',bg=['#1a0f09','#3a2418'],lights=[dict(x=0,y=4,z=3,i=22,d=14),dict(x=0,y=4,z=-6,i=26,d=16)]),
 part(S(1,'library',C([-.5,1.6,3.6],[.2,1.15,0],[-.3,1.5,3.0],[.2,1.1,0]),[A('kid',.15,.4,ry=-.1,face='love',anim='hold')],[P('mem',.1,.93,y=.52,color='#9fdcff',s=.5,g=1.3)]+[P('ball',random.Random(i).uniform(-.9,1.5),random.Random(i+50).uniform(-.6,1.0),r=.035,color='#ffffff',keys=[K(0,y=2.4+random.Random(i+9).uniform(-.6,1.6),lin=1),K(1,y=.9+random.Random(i+9).uniform(-.9,1.4),lin=1)]) for i in range(46)],time='night',ambI=1.4,moon=.6,fogColor='#3a2418',bg=['#1a0f09','#3a2418'],fogD=.02,lights=[dict(x=-.4,y=1.7,z=2.4,i=5,d=7,color='#e6f3ff'),dict(x=0,y=4,z=-3,i=18,d=13)]),b=.27),
 part(S(1,'library',C([.6,1.9,3.6],[-.35,1.5,0],[.4,1.9,3.1],[-.35,1.5,0]),[A('man',-.4,-.1,ry=.25,face='smile',anim='hold')],[P('mem',-.24,.52,y=1.0,color='#22b8e6',s=.6,g=1.3)],time='night',ambI=1.4,moon=.6,fogColor='#3a2418',bg=['#1a0f09','#3a2418'],fogD=.02,lights=[dict(x=.3,y=2.0,z=2.3,i=6,d=7,color='#ffe0b8'),dict(x=0,y=4,z=-3,i=18,d=13)]),a=.27,b=.50),
 part(S(1,'library',C([-.6,1.5,2.0],[2.2,1.5,-1.2],[-.3,1.6,.6],[2.2,1.6,-2.4]),[],[],time='night',ambI=1.4,moon=.6,fogColor='#3a2418',bg=['#1a0f09','#3a2418'],fogD=.02,lights=[dict(x=0,y=3,z=0,i=18,d=12)]),a=.50),
 part(S(2,'room',C([-1.0,2.0,5.0],[0,1.2,0],[-.7,1.8,4.2],[0,1.25,0]),[A('gp',0,-.1,y=.32,ry=.1,face='worry',anim='sit')],[arm,P('boxes',1.75,-.6,list=[[0,.5,0,.8,1,.8,'#6b4a33']]),P('mem',1.75,-.6,y=1.0,color='#ffb84d',s=.8,g=1.8,keys=[K(0,vis=1),K(.75,vis=0)])],**gproom),b=.45),
 part(S(2,'room',C([.3,2.1,4.3],[0,1.4,0],[.2,1.9,3.5],[0,1.5,0]),[A('gp',-.75,-.1,ry=.8,face='worry'),A('me',.8,0,ry=-.75,face='worry',keys=[K(0,face='smile'),K(.65,face='sad')])],[],hud=[H('?',size=230,color='#ffe0a0',x=.27,y=.2,t0=.62)],**gproom),a=.45),
 S(3,'library',C([-.9,1.9,3.8],[.5,1.6,0],[-.6,1.9,2.7],[.8,1.7,-.4]),[A('me',.3,-.2,ry=1.0,face='smile',anim='hold',keys=[K(0,anim='hold'),K(.5,anim='point'),K(.8,anim='hold')])],[P('mem',.95,.35,y=1.2,color='#ffb84d',s=.8,g=1.9)],time='night',ambI=1.45,moon=.6,fogColor='#3a2418',bg=['#1a0f09','#3a2418'],fogD=.02,lights=[dict(x=-.2,y=2.2,z=2.0,i=7,d=8),dict(x=0,y=4,z=-3,i=18,d=13)]),
 part(S(4,'room',C([-.8,2.0,4.8],[0,1.3,0],[-.4,1.9,4.0],[0,1.3,0]),[A('gp',.45,-.2,y=.32,ry=-.25,face='flat',anim='sit'),A('me',-1.05,.3,ry=1.0,face='worry',anim='hold')],[dict(arm,x=.45),P('mem',-.5,.65,y=1.02,color='#ffb84d',s=.6,g=1.5)],**gproom),b=.60),
 part(S(4,'room',C([.2,1.9,2.9],[0,1.45,0],[.1,1.85,2.3],[0,1.5,0]),[A('gp',0,-.2,y=.32,face='flat',anim='sit',keys=[K(0,face='flat'),K(.45,face='shock')])],[arm,P('mem',0,.62,y=.92,color='#ffb84d',s=.7,g=1.2,keys=[K(0,s=.7),K(1,s=.8)]),P('glow',0,.75,color='#ffb050',r=1.2,a=.7,keys=[K(0,s=.01,y=1.3),K(.4,s=.01,y=1.3),K(1,s=1.8,y=1.5)])],wall='#b98a62',floor='#6e4a32',rug='#7a3b3b',time='night',ambI=1.5,lights=[dict(x=0,y=1.6,z=1.6,i=6,d=8,keys=[K(0,s=.6),K(1,s=1.5)])]),a=.60),
 part(S(5,'street',C([-3.2,1.8,7.0],[-.3,1.1,1.6],[1.0,1.7,6.4],[1.1,1.1,1.6]),[A('kid',0,2.0,y=.42,ry=1.57,face='laugh',anim='drive',keys=[K(0,x=-1.0,lin=1),K(1,x=1.5,lin=1)]),A('gpy',0,1.5,ry=1.5,face='happy',anim='run',keys=[K(0,x=-1.9,lin=1),K(1,x=.5,lin=1)])],[P('bike',0,2.0,s=.92,ry=1.57,keys=[K(0,x=-1.0,lin=1),K(1,x=1.5,lin=1)])],**bikeset),b=.72),
 part(S(5,'street',C([.2,1.7,7.0],[.2,1.2,1.6],[.2,1.6,6.2],[.2,1.2,1.6]),[A('kid',0,2.0,ry=.6,face='shock',anim='panic',keys=[K(0,x=-.35,y=.42,rz=0),K(1,x=-.05,y=.65,rz=-.6)]),A('gpy',1.5,1.5,ry=-1.2,face='shock',anim='hold',keys=[K(0,x=1.6),K(1,x=1.2)])],[P('bike',-.2,2.0,s=.92,ry=.9,keys=[K(0,rz=0),K(1,rz=.9,y=.1,x=-.75)])],**bikeset),a=.72),
 part(S(6,'room',C([-.5,1.9,3.2],[0,1.5,0],[-.35,1.85,2.6],[0,1.55,0]),[A('gp',0,-.2,y=.32,ry=-.2,face='worry',anim='sit',keys=[K(0,face='worry'),K(.4,face='smile')])],[arm,P('mem',0,.62,y=.92,color='#ffb84d',s=.6,g=1.2)],**gproom),b=.58),
 part(S(6,'street',C([.1,1.8,5.8],[.15,1.3,1.6],[.1,1.75,5.0],[.15,1.35,1.6]),[A('gpy',.68,1.6,ry=-.35,face='smile',anim='hold'),A('kid',-.28,1.75,y=.55,ry=.8,rz=-.12,face='love',anim='hold')],[P('bike',-1.3,1.2,s=.9,ry=.9,rz=1.25,y=.15)],**bikeset),a=.58),
 S(7,'room',C([.2,2.0,4.9],[0,1.45,0],[.1,1.9,3.9],[0,1.5,0]),[A('gp',.72,-.1,ry=-.7,face='smile',anim='idle',keys=[K(0,x=.8,ry=-.7),K(.6,x=.64)],talk=1),A('me',-.66,0,ry=.7,face='shock',keys=[K(0,face='shock'),K(.55,face='crysmile' if 0 else 'cry'),K(.8,face='love')])],[P('glow',0,.2,y=1.6,color='#ffb050',r=2.6,a=.35)],**gproom),
 S(8,'library',C([.5,2.0,4.8],[0,1.5,0],[.2,1.9,3.7],[0,1.5,0]),[A('lib',0,-.6,face='flat',anim='talk',talk=1)],[P('desk',0,.3,color='#6b4226',s=1.1),P('handset',-.52,-.4,y=1.85,rz=.2),P('boxes',.45,.3,y=1.1,list=[[0,.05,0,.5,.1,.36,'#e9dfc6'],[.02,.14,0,.5,.08,.36,'#d8c9a4']])],time='night',ambI=1.5,moon=.6,fogColor='#3a2418',bg=['#1a0f09','#3a2418'],fogD=.02,lights=[dict(x=.6,y=2.6,z=2.4,i=8,d=9),dict(x=0,y=4,z=-4,i=20,d=13)],hud=[H('9 YEARS LATE',size=100,bg='#d62839',t0=.5,rot=-.04)]),
 part(S(9,'room',C([0,2.0,4.4],[0,1.4,0],[0,2.0,3.9],[0,1.4,0]),[A('me',0,.3,ry=.1,face='smile',talk=1)],[P('handset',.56,.42,y=1.72)],**gproom),b=.36),
 part(S(9,'room',C([0,2.1,4.4],[0,1.35,-.4],[0,2.6,7.4],[0,1.8,-.6]),[A('gp',-.5,-.6,y=.32,ry=.15,face='laugh',anim='sit'),A('me',.85,-.4,ry=-.5,face='love',anim='idle')],
   [dict(arm,x=-.5,z=-.5)]+[P('boxes',0,-2.55,list=[[0,yy,0,5.6,.09,.6,'#6b4226'] for yy in(1.9,2.9,3.9)])]+[P('mem',-2.4+i*.53,-2.5,y=yy+.05,s=.85,g=1.3,color=['#ffb84d','#7fd0ff','#ff8fb0','#a8e07a','#ffd97a'][(i*2+j)%5]) for j,yy in enumerate((1.9,2.9,3.9)) for i in range(10)],
   window=False,tall=True,bg=['#1a0f09','#3a2418'],amb='#ffd9b0',sunC='#ffc48c',wall='#8a6248',floor='#6e4a32',rug='#7a3b3b',time='night',ambI=1.7,lights=[dict(x=0,y=2.8,z=1.8,i=12,d=11)],fogD=.01,fadeOut=.93),a=.36)]
save('11-the-library-lends-memories',dict(title='In This Town, the Library Lends Memories',voice='af_heart',speed=.95,cine=True,cast=cast,lines=lines,shots=sh,
 sfx=[[0,.5,'ding'],[1,.02,'heart'],[1,.3,'waves'],[2,.7,'beat'],[3,.45,'heart'],[4,.62,'cork'],[5,.05,'bikebell'],[5,.74,'gasp'],[6,.6,'heart'],[7,.55,'heart'],[8,.02,'phone'],[9,.4,'heart'],[9,.6,'ding']]))
# ================ 12 phone
cast=dict(me=dict(skin='#d9a074',shirt='#d9b13a',pants='#2f3d5c',hair='bob',hairColor='#8a3b1e'),
 pj=dict(skin='#d9a074',shirt='#8fb7d6',stripe='#e8f1f8',pants='#8fb7d6',hair='bob',hairColor='#8a3b1e'),
 m1=dict(skin='#8d5a3b',shirt='#2f6b5a',pants='#2b2d42',hair='short',hairColor='#1f1512'),
 br=dict(skin='#e8b48c',shirt='#ffffff',pants='#fff',hair='bun',hairColor='#5b3218',dress=True),
 gr=dict(skin='#b97a50',shirt='#23263a',pants='#23263a',hair='short',hairColor='#20150f',tie='#d9b13a'))
nt=dict(time='night',ambI=1.35,moon=1.2,mist=3)
bl=[dict(x=0,y=2.7,z=.7,i=9,d=9,color='#ffd79a')]
lines=[['a',"I live in a town where the old phone rings every night, at nine.",.40],
['b',"If you answer it, you hear the sound of tomorrow.",.45],
['c',"Hear rain? Bring an umbrella. Hear music? Somebody's getting married.",.45],
['d',"Last night, it was my turn.",.45],
['e',"I picked it up. I heard waves. Then seagulls. Then a ship.",.55],
['f',"I laughed. The sea is a thousand miles away.",.45],
['g',"So I went home, and I went to sleep.",.60],
['h',"This morning, my slippers were floating.",.60],
['i',"I opened the window. And there it was.",1.1],
['j',"And somewhere, deep under the water,",.55],
['k',"the phone was ringing.",2.6,.82]]
bed=[P('bed',color='#8c5a3c'),P('blanket',color='#c46a4a')]
rm=dict(wall='#6f8f8a',floor='#6e4a32',rug='#a65a3e')
sh=[S(0,'plaza',C([0,2.6,11],[0,1.9,0],[0,2.3,7.4],[0,1.9,0]),[],[P('booth',0,0,ry=.15),P('glow',0,.6,y=2.6,color='#ffb860',r=4.5,a=.45)],lights=bl,hud=[H('9:00 PM',size=100,color='#ffe0a0',t0=.55,y=.18)],**nt),
 S(1,'plaza',C([2.0,2.0,5.0],[0,1.7,0],[1.4,1.9,3.8],[0,1.7,0]),[A('m1',.1,.05,ry=.35,face='flat',keys=[K(0,face='flat'),K(.55,face='shock')])],[P('booth',0,0,ry=.15),P('handset',.64,.12,y=1.78,ry=.4)],lights=[dict(x=.7,y=2.4,z=1.9,i=7,d=8,color='#ffd79a')],**nt),
 part(S(2,'street',C([0,2.1,7.2],[0,1.5,1],[0,2.0,6.2],[0,1.5,1]),[A('m1',0,1.8,ry=.25,face='smug',anim='walk',keys=[K(0,x=-1.1,ry=.9,lin=1),K(1,x=.6,ry=.9,lin=1)])],[P('cone',0,1.85,r=1.05,h=.55,n=8,color='#c0392b',keys=[K(0,x=-.75,y=3.0,lin=1),K(1,x=.95,y=3.0,lin=1)]),P('cyl',0,1.85,r=.03,h=1.4,color='#333',keys=[K(0,x=-.75,y=2.2,lin=1),K(1,x=.95,y=2.2,lin=1)])],rain=1,bg=['#5c6f80','#9fb0ba'],ambI=1.8,moon=1.0,sunC='#cfdbe6'),b=.40),
 part(S(2,'plaza',C([0,2.1,6.6],[0,1.5,0],[0,1.95,5.2],[0,1.5,0]),[A('br',-.6,.6,ry=.5,face='love',anim='dance'),A('gr',.6,.6,ry=-.5,face='love',anim='dance',ph=.4)],[P('boxes',0,-.4,list=[[-1.6,1.7,0,.2,3.4,.2,'#fff'],[1.6,1.7,0,.2,3.4,.2,'#fff'],[0,3.45,0,3.5,.25,.25,'#fff']])]+[P('ball',-1.6+i*.4,-.25,y=3.5+.12*(i%2),r=.2,color=['#ff8fb0','#fff','#ffd23f'][i%3]) for i in range(9)]+[P('heart',0,.6,y=3.0,s=.4,bob=.1,spin=1.5)],time='sunset'),a=.40),
 S(3,'plaza',C([-1.6,2.1,7.6],[0,1.6,0],[-1.2,2.0,5.6],[.1,1.6,0]),[A('me',-1.2,2.2,ry=2.6,face='worry',anim='walk',keys=[K(0,x=-1.5,z=3.4,ry=2.65,lin=1),K(1,x=-.55,z=1.7,ry=2.65,lin=1)])],[P('booth',.3,0,ry=-.2,shake=.012),P('glow',.3,.6,y=2.6,color='#ffb860',r=4,a=.45)],lights=[dict(x=0,y=2.7,z=1,i=10,d=9,color='#ffd79a')],**nt),
 S(4,'plaza',C([.9,2.0,3.9],[0,1.75,0],[.35,1.9,2.4],[.05,1.8,0]),[A('me',.05,.15,ry=.15,face='flat',keys=[K(0,face='flat'),K(.28,face='shock'),K(.5,face='worry'),K(.72,face='shock')])],[P('booth',0,0,off=True),P('handset',.6,.3,y=1.78,ry=.2)],lights=[dict(x=.6,y=2.3,z=2.0,i=6,d=8,color='#ffd79a')],**nt),
 part(S(5,'plaza',C([0,2.0,4.6],[0,1.6,0],[0,1.9,3.8],[0,1.65,0]),[A('me',0,.5,ry=.1,face='laugh')],[P('booth',.9,-1.6,ry=-.2)],lights=[dict(x=.6,y=2.3,z=2.6,i=8,d=9,color='#ffd79a')],**nt),b=.35),
 part(S(5,'void',C([0,2.2,7.0],[0,1.7,0],[0,2.1,6.2],[0,1.7,0]),[],[P('sign',0,0,text='THE SEA\n1000 MILES',w=2.9,h=1.3,y=2.2,post=1.9,bg='#2f6b5a',bd='#fff',color='#fff',rz=.04)]+[P('ball',x,z,r=r,color='#c9995c',y=-r*.7) for x,z,r in((-7,-14,6),(6,-18,8),(0,-26,9))],floor='#d8ad6c',bg=['#4fa8dc','#f6dfae'],fogD=.008),a=.35),
 S(6,'room',C([1.9,2.9,4.6],[0,.8,-.2],[1.5,2.4,3.7],[0,.9,-.4]),[A('pj',0,-.55,y=.45,face='sleep',anim='sleep',s=.95)],bed+[P('slippers',1.25,1.1,ry=.3)],time='night',ambI=1.3,lights=[dict(x=1.8,y=2.4,z=1.2,i=7,d=9,color='#9fc4ff')],hud=[H('Zzz',x=.66,y=.25,size=120,rot=-.12)],**rm),
 S(7,'room',C([1.0,2.3,6.0],[.45,1.0,.6],[.8,1.9,5.2],[.45,1.0,.6]),[A('pj',-.35,-.55,y=.75,face='shock',anim='sit',keys=[K(0,face='sleep'),K(.4,face='shock')])],[P('bed',-.35,color='#8c5a3c'),P('blanket',-.35,color='#c46a4a'),P('water',0,.8,w=8.6,d=7.4,n=40,y=.42,amp=.035,color='#4fb7c9',a=.62),P('slippers',.95,1.35,ry=.6,bob=.05,s=1.15,keys=[K(0,x=.75,y=.47,ry=.3),K(1,x=1.15,y=.47,ry=.9)])],**rm),
 part(S(8,'void',C([0,1.9,4.2],[0,1.7,0],[0,1.85,3.2],[0,1.7,0]),[A('pj',0,-.55,face='worry',anim='idle',keys=[K(0,face='worry',anim='hold'),K(.6,face='shock',anim='idle')])],[P('boxes',0,0,list=[[-2.4,2,0,2.6,6,.2,'#6f8f8a'],[2.4,2,0,2.6,6,.2,'#6f8f8a'],[0,.1,0,2.4,1.6,.2,'#6f8f8a'],[0,4.2,0,2.4,1.9,.2,'#6f8f8a'],[-1.15,2.1,.05,.12,2.5,.25,'#fff'],[1.15,2.1,.05,.12,2.5,.25,'#fff'],[0,.92,.08,2.5,.12,.4,'#fff'],[0,3.28,.05,2.5,.12,.25,'#fff']]),P('wall',0,-2.5,color='#a9bdb8',h=14),P('boxes',-1.65,.35,ry=1.0,list=[[0,2.1,0,1.1,2.3,.08,'#fff'],[0,2.1,.02,.95,2.1,.08,'#a9e1f7']]),P('boxes',1.65,.35,ry=-1.0,list=[[0,2.1,0,1.1,2.3,.08,'#fff'],[0,2.1,.02,.95,2.1,.08,'#a9e1f7']])],floor='#6f8f8a',fogD=0),b=.45),
 part(S(8,'flood',C([0,2.6,9],[0,1.8,-6],[0,5.4,11],[0,1.0,-9]),[],[P('water',0,-20,w=90,d=80,n=110,y=0,amp=.10,color='#1f8fb0',a=.93),P('ship',0,-24,s=1.5,keys=[K(0,x=6,lin=1),K(1,x=1.5,lin=1)],bob=.12)]+[P('boxes',0,-4-i,list=[[0,0,0,.18,.12,.4,'#fff',.05]],keys=[K(0,x=-3+i*1.4,y=4.6+i*.5,lin=1),K(1,x=-1+i*1.5,y=5.2+i*.4,lin=1)]) for i in range(0)],fogD=.012,shadowSize=16),a=.45),
 S(9,'void',C([0,3.4,10.5],[0,3.6,0],[0,2.6,8.6],[0,2.0,0]),[],[P('booth',0,0,ry=.25),P('glow',0,.7,y=2.5,color='#ffb860',r=4,a=.5)]+[P('beam',x,z,y=6,r=1.5,h=13,rz=.25,a=.10) for x,z in((-3,-3),(0,-5),(3,-2))]+[P('ball',random.Random(i).uniform(-2.4,2.4),random.Random(i+5).uniform(-2,3),r=random.Random(i+7).uniform(.03,.09),color='#d8f6ff',keys=[K(0,y=random.Random(i+11).uniform(-1,5),lin=1),K(1,y=random.Random(i+11).uniform(-1,5)+2,lin=1)]) for i in range(34)]+[P('fish',0,1.2+i*.3,ry=1.57,s=1.1,color=['#ff9b3f','#ffd23f','#7fe0d0'][i%3],keys=[K(0,x=-3.6+i*.6,y=2.6+i*.45,lin=1),K(1,x=-.8+i*.6,y=2.8+i*.45,lin=1)]) for i in range(4)],
   time='night',floor='#4f7d86',bg=['#2f9fc0','#0b3550'],fogColor='#0e4a68',fogD=.05,amb='#6fd0ea',ambI=1.7,moon=1.6,sunC='#a8ecff',lights=[dict(x=0,y=2.6,z=1.0,i=12,d=9,color='#ffd79a')]),
 S(10,'void',C([.5,2.0,5.4],[0,1.9,0],[.25,1.95,2.3],[-.1,1.85,-.3]),[],[P('booth',0,0,ry=.12,shake=.006),P('glow',0,-.1,y=2.7,color='#ffb860',r=2.4,a=.4)]+[P('beam',x,z,y=6,r=1.5,h=13,rz=.25,a=.10) for x,z in((-3,-3),(0,-5),(3,-2))]+[P('ball',random.Random(i).uniform(-1.6,1.6),random.Random(i+5).uniform(-1.6,1.6),r=random.Random(i+7).uniform(.02,.06),color='#d8f6ff',keys=[K(0,y=random.Random(i+11).uniform(-1,4),lin=1),K(1,y=random.Random(i+11).uniform(-1,4)+2.4,lin=1)]) for i in range(34)]+[P('fish',0,-1.8,ry=1.57,s=1.2,keys=[K(0,x=-2.4,y=2.8,lin=1),K(1,x=2.2,y=3.0,lin=1)])],
   time='night',floor='#4f7d86',bg=['#2f9fc0','#0b3550'],fogColor='#0e4a68',fogD=.05,amb='#6fd0ea',ambI=1.6,moon=1.4,sunC='#a8ecff',lights=[dict(x=.2,y=2.5,z=.9,i=7,d=8,color='#ffd79a')],fadeOut=.86)]
save('12-the-phone-plays-tomorrow',dict(title='In This Town, the Phone Plays Tomorrow',voice='bf_emma',speed=.92,cine=True,cast=cast,lines=lines,shots=sh,
 sfx=[[0,.45,'ring'],[0,.75,'ring'],[1,.3,'lock'],[2,.0,'swoosh'],[2,.45,'cheer'],[3,.05,'ring'],[3,.6,'ring'],[4,.02,'lock'],[4,.3,'waves'],[4,.55,'gull'],[4,.76,'horn'],[7,.0,'waves'],[7,.4,'bubbles'],[8,.42,'waves'],[8,.5,'gull'],[8,.72,'horn'],[9,.0,'bubbles'],[9,.5,'bubbles'],[10,.02,'ringfar'],[10,.36,'ringfar'],[10,.68,'ringfar'],[10,.3,'bubbles']]))
# ================ 13 pigeons
cast=dict(me=dict(skin='#e8b48c',shirt='#c0392b',pants='#34495e',hair='spiky',hairColor='#a8562a'),
 dad=dict(skin='#e8b48c',shirt='#4a7c59',pants='#5b4a3a',hair='short',hairColor='#a8562a',beard=True,big=1.08),
 lady=dict(skin='#8d5a3b',shirt='#8e6bbf',pants='#33415c',hair='bun',hairColor='#1f1512',dress=True))
PG=lambda x,z,**k:P('pigeon',x,z,**k)
cols=['#8c97a8','#a4a9b3','#7d8698','#9a8f8a']
lines=[['a',"I live in a town where the police are pigeons.",.35],
['b',"Nobody voted for this. One day, they just had hats.",.40],
['c',"You can't eat a sandwich outside. That's evidence.",.35],
['d',"My dad got a ticket, for owning a croissant.",.30],
['e',"Last week, they arrested me. For one french fry.",.40],
['f',"The judge was a pigeon. The jury? Twelve pigeons.",.45],
['g',"But I had a very good lawyer.",.50],
['h',"My lawyer was a cat.",.75],
['i',"The case was closed in four seconds.",.55],
['j',"So now, the police are cats.",.45],
['k',"Yesterday, they arrested the vacuum cleaner.",2.2]]
jury=[PG(-1.75+.0*r,-.9+c*.0,ph=0) for r in range(0) for c in range(0)]
def jurybox(**k): return [P('boxes',0,-1.6,list=[[0,.35,.2,4.2,.7,.5,'#6b4226'],[0,.85,-.45,4.2,1.7*.5,.5,'#5e3a22'],[0,1.3,-1.0,4.2,1.4,.5,'#523220']])]+[PG(-1.45+c*.97,-1.35-r*.66,y=.7+r*.62,s=.78,hat=False,color=cols[(c+r)%4],ph=(c*1.3+r*2.1),**k) for r in range(3) for c in range(4)]
sh=[S(0,'street',C([0,2.1,8.6],[0,1.3,1.5],[0,1.8,7.0],[0,1.3,1.6]),[A('me',-1.05,.6,ry=.4,face='worry',anim='idle')],[PG(.35,2.3,ry=.1,s=1.2),PG(1.45,1.3,ry=-.35,ph=2,color=cols[1]),PG(-.95,2.9,ry=.4,ph=4,color=cols[2],s=.62)]),
 part(S(1,'plaza',C([0,1.8,6.2],[0,.9,1],[0,1.7,5.6],[0,.9,1]),[],[PG(-1.15,1.4,ph=1,hat=False,peck=1,ry=.5),PG(0,1.0,ph=2,hat=False,color=cols[1],ry=-.2),PG(1.15,1.6,ph=3,hat=False,peck=1,color=cols[2],ry=-.5)]),b=.52),
 part(S(1,'plaza',C([0,1.6,6.2],[0,1.15,1],[0,1.5,5.0],[0,1.25,1]),[],[PG(-1.0,1.4,ph=1,ry=.25,still=1),PG(0,1.6,ph=2,color=cols[1],still=1,s=1.12),PG(1.0,1.4,ph=3,color=cols[2],ry=-.25,still=1)],hud=[H('POLICE',size=130,bg='#1d2f5e',color='#ffd23f',t0=.25,y=.14)]),a=.52),
 part(S(2,'plaza',C([.7,2.1,5.2],[0,1.4,.6],[.4,1.9,4.2],[0,1.4,.6]),[A('lady',0,.6,ry=.15,face='happy',anim='hold')],[P('sandwich',.08,1.35,y=1.2,s=.95),P('boxes',0,-.2,list=[[0,.55,0,3,.14,.8,'#8a5a36'],[-1.2,.27,0,.14,.55,.7,'#333'],[1.2,.27,0,.14,.55,.7,'#333']])]),b=.52),
 part(S(2,'plaza',C([-.5,2.0,7.0],[.1,1.7,.6],[-.3,1.9,6.2],[.1,1.75,.6]),[A('lady',-.6,.5,ry=.6,face='shock',anim='panic')],[PG(1.25,.3,ry=-.9,s=.9),P('sandwich',.0,1.4,y=1.55,s=.9,keys=[K(0,x=.0,y=1.35),K(1,x=.75,y=1.95)]),PG(.55,1.0,ry=-.3,flap=1,ph=1,color=cols[2],keys=[K(0,x=.1,y=1.68),K(1,x=.8,y=2.28)])],hud=[H('EVIDENCE',size=115,bg='#ffd23f',color='#1d1a24',t0=.15,rot=-.05,y=.13)]),a=.52),
 S(3,'street',C([-.5,2.0,7.4],[.1,1.45,1.5],[-.2,1.8,6.3],[.1,1.45,1.5]),[A('dad',-.8,1.4,ry=.7,face='shock',anim='hold')],[P('croissant',-.42,2.1,y=1.45,s=1.0,ry=.5,rz=.2),PG(1.0,1.9,ry=-.9,s=1.2,still=1),P('sign',.72,2.0,text='TICKET\n$500',w=1.0,h=.76,y=2.5,bg='#fff8dc',bd='#d62839',color='#d62839',ry=-.25,keys=[K(0,s=.01),K(.35,s=.01),K(.45,s=1.15),K(1,s=1.15)])]),
 part(S(4,'night',C([0,2.4,7.0],[0,1.3,1],[0,2.1,5.6],[0,1.35,1]),[A('me',0,1.2,face='shock',anim='cheer')],[PG(-1.35,1.9,ry=.9,s=1.1,ph=1,still=1),PG(1.35,1.9,ry=-.9,s=1.1,ph=2,color=cols[1],still=1),PG(-.9,-.1,y=.0,ry=.4,ph=3,color=cols[2]),PG(1.0,-.1,ry=-.4,ph=4)],time='night',ambI=1.7,moon=1.2,lights=[dict(x=-2,y=3,z=3,i=18,d=11,color='#ff4a4a',keys=[K(i/8,s=float(i%2),lin=1) for i in range(9)]),dict(x=2,y=3,z=3,i=18,d=11,color='#4a7dff',keys=[K(i/8,s=float((i+1)%2),lin=1) for i in range(9)]),dict(x=0,y=3,z=4,i=8,d=9,color='#ffe9c4')]),b=.52),
 part(S(4,'void',C([0,1.9,3.3],[0,1.55,0],[0,1.7,2.4],[0,1.5,0]),[],[P('boxes',0,0,list=[[0,.6,0,1.5,1.2,1.1,'#39465f',.06],[0,1.28,0,1.0,.1,.8,'#6b2d3a',.05]]),P('boxes',0,0,y=1.42,rz=.25,list=[[0,0,0,.72,.14,.14,'#ffd23f',.03]]),P('sign',0,-.6,text='EXHIBIT A',w=1.7,h=.5,y=2.35,bg='#fff8dc',bd='#1d2f5e',color='#1d2f5e')],floor='#3a3f52',bg=['#2b3350','#56618a'],time='night',ambI=1.7,lights=[dict(x=0,y=3.0,z=1.6,i=11,d=8,color='#fff0c8')]),a=.52),
 part(S(5,'court',C([0,2.1,4.4],[0,1.6,-1.6],[0,2.1,3.0],[0,1.42,-1.6]),[],[PG(0,-1.6,y=1.6,s=1.15,wig=1,still=1),P('boxes',.75,-1.4,y=1.62,list=[[0,.05,0,.4,.1,.4,'#4a2c17']]),P('boxes',.75,-1.35,y=1.75,list=[[0,.12,0,.2,.2,.34,'#c98b4a'],[.34,.12,0,.5,.07,.07,'#8a5a36']],keys=[K(0,rz=.7),K(.3,rz=.7),K(.38,rz=0),K(.5,rz=.7),K(.58,rz=0),K(1,rz=0)])]),b=.48),
 part(S(5,'room',C([-.4,2.4,5.2],[0,1.4,-1.6],[.3,2.2,4.6],[0,1.4,-1.6]),[],jurybox(),window=False,wall='#8a5f3c',floor='#5e3d28',rug='#7d2b35'),a=.48),
 S(6,'court',C([.6,2.0,5.6],[0,1.4,0],[.2,1.8,3.6],[0,1.55,.4]),[A('me',0,.5,ry=.1,face='smug',keys=[K(0,face='worry'),K(.45,face='smug')],talk=0)],[PG(-1.6,-.6,ph=1,ry=.6),PG(1.6,-.6,ph=2,ry=-.6,color=cols[1])]),
 S(7,'court',C([0,1.5,5.4],[0,1.0,.4],[0,1.35,2.7],[0,1.25,.4]),[],[P('cat',0,.4,s=1.25,tie='#c0392b',nob=1,f=dict(face='smug'),keys=[K(0,face='flat'),K(.45,face='smug')]),P('suitcase',.95,.6,s=1.1,color='#3a2418')]),
 S(8,'court',C([0,2.1,6.0],[0,1.6,0],[0,2.1,5.2],[0,1.7,0],shake=.01),[A('me',-1.35,.2,ry=.6,face='laugh',anim='cheer')],[P('cat',.9,.5,s=1.1,ry=-.4,tie='#c0392b',f=dict(face='smug'))]+[PG(-1.4+i*.55,-1.2,flap=1,ph=i*1.1,color=cols[i%4],s=.8,ry=(i%3-1)*.8,hat=False,keys=[K(0,y=.8+(i%3)*.4,lin=1),K(.1+.05*(i%3),y=.9+(i%3)*.4,lin=1),K(.75+.06*(i%4),y=7.5,x=-2.4+i*.9,lin=1)]) for i in range(6)]+[P('feather',-1.3+i*.24,.3+(i%4)*.35,ph=i,spin=1.5,rz=.4,color=cols[i%4],keys=[K(0,y=2.6+(i%5)*.35,vis=0,lin=1),K(.25,y=2.6+(i%5)*.35,vis=1),K(1,y=.9+(i%5)*.3,lin=1)]) for i in range(12)],hud=[H('0:04',size=150,bg='#14182e',color='#ff5a4a',y=.16)]),
 S(9,'street',C([0,1.8,6.8],[0,1.1,1.5],[0,1.6,5.0],[0,1.1,1.5]),[],[P('cat',0,2.1,s=1.3,hat=1,f=dict(face='smug')),P('cat',-1.25,1.4,hat=1,s=1.1,ry=.3,ph=1,color='#7a7f8c',c2='#e6e8ee',f=dict(face='bored')),P('cat',1.25,1.4,hat=1,s=1.1,ry=-.3,ph=2,color='#3a3540',c2='#f2f2f2',f=dict(face='flat'))]),
 part(S(10,'room',C([0,2.0,5.4],[0,1.05,0],[0,1.7,4.3],[0,1.1,0]),[],[P('vacuum',0,.2,s=1.15,shake=.012,f=F('cry',.36,.50,.55)),P('cat',-1.15,.5,hat=1,ry=.8,f=dict(face='angry')),P('cat',1.15,.5,hat=1,ry=-.8,ph=1,color='#7a7f8c',c2='#e6e8ee',f=dict(face='angry'))],wall='#d9b98a',floor='#8a5f3c',rug='#4a7c8c'),b=.55),
 part(S(10,'room',C([0,1.7,5.0],[0,1.35,0],[0,1.65,4.3],[0,1.35,0]),[],[P('vacuum',0,-.5,s=1.55,f=F('cry',.36,.50,.55)),P('boxes',0,.35,list=[[i*.3,1.5,0,.07,3.6,.07,'#aab2bd'] for i in range(-6,7)]),P('sign',0,.5,text='VERY LOUD',w=1.5,h=.5,y=2.75,bg='#d62839',bd='#fff',color='#fff',rz=-.05)],window=False,wall='#6d7686',floor='#4b4f5a',rug='#4b4f5a'),a=.55)]
save('13-the-police-are-pigeons',dict(title='In This Town, the Police Are Pigeons',voice='am_michael',speed=1.0,cine=True,cast=cast,lines=lines,shots=sh,
 sfx=[[0,.6,'coo'],[1,.1,'coo'],[1,.56,'pop'],[2,.55,'flutter'],[2,.6,'coo'],[3,.4,'pop'],[4,.1,'gasp'],[4,.55,'ding'],[5,.26,'gavel'],[5,.55,'coo'],[6,.5,'sneak'],[7,.55,'meow'],[8,.05,'flutter'],[8,.3,'flutter'],[9,.45,'meow'],[10,.1,'vac'],[10,.6,'clang'],[10,.78,'end']]))
