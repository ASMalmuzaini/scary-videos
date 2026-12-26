import json
def save(d,e): json.dump(e,open(f'/home/claude/scary-videos/episodes/{d}/episode.json','w'),indent=1,ensure_ascii=False)
def A(who,x=0,z=0,**k): return dict(who=who,x=x,z=z,**k)
def K(t,**k): return dict(t=t,**k)
def S(line,set,cam,actors=(),props=(),**k): return dict(line=line,set=set,cam=cam,actors=list(actors),props=list(props),**k)
def C(p,l,p2=None,l2=None,**k):
    d=dict(p=p,l=l,**k)
    if p2:d['p2']=p2
    if l2:d['l2']=l2
    return d
# ---------------- 1 lying
cast=dict(me=dict(skin='#c98d63',shirt='#d9a514',pants='#2f3b57',hair='spiky',hairColor='#20150f',shoes='#d8d2c6'),
 dad=dict(skin='#b97a50',shirt='#7d2f2a',pants='#2c2f3a',hair='short',hairColor='#20150f',beard=True,big=1.18),
 sis=dict(skin='#c98d63',shirt='#4f7f8f',pants='#3a3350',hair='long',hairColor='#20150f',big=.78))
lines=[['a',"I live in a town where you never leave the light.",.40],
['b',"Because after dark, something is out there. Standing. Waiting.",.40],
['c',"Nobody has ever seen its face. We only see the eyes.",.50],
['d',"Last night, our lamp began to die.",.45],
['e',"Dad gave me the last bulb. He said: run. And don't look back.",.45],
['f',"I ran from light to light. Behind me, they went out. One by one.",.40],
['g',"Then the last one died. And I was in the dark.",.70],
['h',"I held up the bulb. And I finally saw them.",.60],
['i',"Hundreds of them. Every single one was holding a broken lamp.",.70],
['j',"They were never hunting us.",.55],
['k',"They were only asking for light.",2.6,.82]]
import random;random.seed(4)
W=lambda x,z,ry=0,s=1,**k:dict(type='wraith',x=x,z=z,ry=ry,s=s,**k)
crowd=[]
for z in range(0,15):
    for i in range(6):
        x=(i-2.5)*1.25+random.uniform(-.3,.3); zz=-5.2-z*1.5+random.uniform(-.4,.4); crowd.append(W(x,zz,random.uniform(-.12,.12),random.uniform(.85,1.12)))
sh=[S(0,'lane',C([.0,3.2,11],[0,1.5,0],[0,1.9,7.4],[0,1.5,1]),[A('me',.35,2.6,ry=.15,face='worry',talk=1),A('sis',-.75,2.5,ry=.3,face='worry')],rain=1,mist=7,focusZ=0),
{**S(1,'lane',C([2.2,2,6.4],[-.6,1.5,-3],[1.0,1.9,3.6],[-.6,1.7,-5]),[],[W(-1.2,-6.2,.2,1.05),W(.6,-11,0,1),W(-2,-15,.1,1.1)],rain=1,mist=9,lampWave=dict(z0=-2.5,z1=-2.5,on=1),fogD=.05,moon=.8,focusZ=1)},
S(2,'den',C([0,1.7,4.2],[0,1.75,-3],[0,1.8,1.2],[0,1.85,-3]),[],[dict(type='boxes',z=-2.7,list=[[0,2,0,2.6,2.9,.1,'#4a3a30'],[0,2,.03,2.3,2.6,.1,'#22335f']]),dict(type='boxes',z=-2.6,list=[[0,2,0,.08,2.6,.1,'#4a3a30'],[0,2,0,2.3,.08,.1,'#4a3a30']]),
 dict(type='glow',color='#dfe9ff',r=.42,a=1,x=-.75,y=2.35,z=-2.5,keys=[K(0,vis=0),K(.45,vis=1),K(.80,vis=0),K(.84,vis=1)]),dict(type='glow',color='#dfe9ff',r=.42,a=1,x=-.38,y=2.35,z=-2.5,keys=[K(0,vis=0),K(.45,vis=1),K(.80,vis=0),K(.84,vis=1)]),
 dict(type='glow',color='#dfe9ff',r=.3,a=1,x=.45,y=1.9,z=-2.5,keys=[K(0,vis=0),K(.62,vis=1)]),dict(type='glow',color='#dfe9ff',r=.3,a=1,x=.72,y=1.9,z=-2.5,keys=[K(0,vis=0),K(.62,vis=1)])],window=False,lights=[dict(x=1.6,y=2.2,z=1.4,i=9,flicker=1)],mist=0,ambI=.8),
S(3,'den',C([1.7,2.4,4.9],[0,1.3,0],[.9,1.8,3.2],[0,1.35,0]),[A('dad',-1.15,-.5,ry=.6,face='worry'),A('sis',1.25,-.4,ry=-.7,face='shock',anim='shiver'),A('me',.15,-1.2,face='worry')],[dict(type='desk',z=.35,color='#4b3527'),dict(type='lantern',y=1.0,z=.35,s=1.5,g=1.6,keys=[K(0,vis=1),K(.5,vis=0),K(.55,vis=1),K(.72,vis=0),K(.78,vis=1),K(.9,vis=0)])],window=False,lights=[dict(x=0,y=1.9,z=.6,i=9,flicker=1,keys=[K(0,s=1),K(.48,s=1),K(.5,s=.12),K(.55,s=.9),K(.71,s=.9),K(.72,s=.1),K(.78,s=.6),K(.9,s=.05)])],ambI=.75),
{**S(4,'den',C([-1.9,2.1,3.6],[0,1.4,0],[-1.4,2.0,2.7],[.05,1.5,0]),[A('dad',-.75,-.1,ry=1.15,face='worry',anim='hold',talk=1),A('me',.85,.1,ry=-1.1,face='worry',anim='hold')],[dict(type='bulb',x=.08,y=1.32,z=.12,s=1.25)],window=False,lights=[dict(x=.1,y=1.7,z=1.2,i=6)],ambI=.7),'to':.60},
{**S(4,'den',C([.3,1.9,2.5],[-.2,1.95,-.2],[.15,2.0,1.7],[-.2,2.05,-.2]),[A('dad',-.2,-.2,ry=.25,face='worry',talk=1)],[],window=False,lights=[dict(x=.7,y=1.4,z=1.5,i=4.5)],ambI=.7),'from':.60},
{**S(5,'lane',C([.9,1.7,-1.5],[.1,1.45,4],[.9,1.7,-9.5],[.1,1.45,-4],lin=1,shake=.012),[A('me',.1,0,ry=3.14,face='shock',anim='run',keys=[K(0,z=3.6,lin=1),K(1,z=-4.4,lin=1)])],[dict(type='bulb',x=.62,y=1.55,s=1,keys=[K(0,z=3.2,lin=1),K(1,z=-4.8,lin=1)])],rain=1,mist=5,lights=[dict(follow='me',x=.4,y=1.8,z=-1.2,i=9,d=6)],focusZ=-6),'to':.45},
{**S(5,'lane',C([0,3.1,-15],[0,1.2,-4],[0,2.4,-19],[0,1.4,-9],lin=1,shake=.014),[A('me',0,0,ry=3.14,face='shock',anim='run',keys=[K(0,z=-6,lin=1),K(1,z=-13,lin=1)])],[dict(type='bulb',x=.5,y=1.55,keys=[K(0,z=-6.4,lin=1),K(1,z=-13.4,lin=1)])],rain=1,mist=5,lampWave=dict(z0=6,z1=-10.5),lights=[dict(follow='me',x=.4,y=1.8,z=-1.2,i=9,d=6)]),'from':.45},
S(6,'lane',C([0,2.6,8.6],[0,1.4,0],[0,2.2,6.6],[0,1.4,0]),[A('me',0,1,face='shock',anim='shiver')],[],rain=1,mist=8,mistZ=2,lampWave=dict(z0=-60,z1=-60,on=0),lights=[dict(x=.92,y=3.2,z=.2,i=26,d=11,keys=[K(0,s=1),K(.28,s=1),K(.3,s=.1),K(.36,s=.9),K(.44,s=.9),K(.46,s=.0)]),dict(x=0,y=1.7,z=2.2,i=2.6,d=5)],lit=False,ambI=.85),
{**S(7,'lane',C([.5,1.9,5.3],[0,1.7,1],[.35,1.9,4.6],[0,1.8,1]),[A('me',0,1.4,ry=.1,face='worry',anim='idle',keys=[K(0,anim='hold'),K(.5,anim='hold')])],[dict(type='bulb',x=.62,y=1.3,z=2.0,s=1.3,keys=[K(0,y=1.2),K(1,y=2.0)])],rain=1,mist=6,lamps=False,lit=False,lights=[dict(x=.9,y=1.9,z=3.0,i=5.5,d=9)]),'to':.52},
{**S(7,'lane',C([1.1,2.3,5.2],[-.1,1.9,-3],[.8,2.3,4.4],[-.1,2,-4]),[A('me',0,1.4,ry=3.14,anim='hold')],[dict(type='bulb',x=0,y=2.55,z=.9,s=1.3,g=2.2),W(-1.0,-3.2,.15,1.05),W(.85,-3.7,-.1,1.12),W(0,-5.2,0,1)]+crowd[6:30],rain=1,mist=5,lamps=False,lit=False,lights=[dict(x=0,y=2.4,z=-.6,i=26,d=14,keys=[K(0,s=0),K(.35,s=1)])],flash=.32,ambI=1.3),'from':.52},
{**S(8,'lane',C([0,3.0,3.4],[0,1.7,-5],[0,7.6,6.8],[0,.6,-9]),[A('me',0,1.2,ry=3.14,anim='hold')],[dict(type='bulb',x=0,y=2.5,z=.7,s=1.3,g=2.2)]+crowd,rain=1,mist=4,lamps=False,lit=False,lights=[dict(x=0,y=2.8,z=-2,i=40,d=26,decay=1.1)],ambI=1.7,moon=1.6,fogD=.026),'to':.42},
{**S(8,'lane',C([.9,1.6,-.4],[.3,1.25,-3.2],[.75,1.5,-1.2],[.35,1.2,-3.2]),[],[W(0,-3.2,.1,1.05),W(-1.6,-4.6,.1,1),W(1.7,-4.8,-.1,1.1),W(.2,-6.2,0,1.05)],rain=1,mist=3,lamps=False,lit=False,lights=[dict(x=.9,y=2.0,z=-1.2,i=13,d=9)],ambI=1.5),'from':.42},
S(9,'lane',C([-.9,2.0,3.6],[.2,1.6,0],[-.7,1.9,2.9],[.25,1.6,0]),[A('me',-.1,.7,ry=.95,face='shock',keys=[K(0,face='shock',anim='hold'),K(.55,face='sad',anim='hold')])],[dict(type='bulb',x=.62,y=1.4,z=1.1,s=1.1),W(1.5,-1.2,-.6,1.0)],rain=1,mist=3,lamps=False,lit=False,lights=[dict(x=.7,y=1.9,z=2.0,i=7,d=9)],ambI=1.3),
{**S(10,'lane',C([.2,1.9,4.6],[.35,1.6,0],[.2,2.0,4.0],[.35,1.7,0]),[A('me',-.55,.6,ry=1.15,face='smile',anim='hold')],[W(1.0,.3,-1.05,1.0),dict(type='bulb',s=1.15,g=1.7,keys=[K(0,x=.0,y=1.4,z=.75),K(.35,x=.3,y=1.35,z=.75),K(1,x=.42,y=1.22,z=.78)])],rain=1,mist=3,lamps=False,lit=False,lights=[dict(x=.3,y=1.9,z=2.0,i=8,d=10)],ambI=1.3),'to':.40},
{**S(10,'lane',C([0,2.6,4.0],[0,1.8,-6],[0,7.2,8.4],[0,1.0,-11]),[A('me',-.5,1.2,ry=3.0,anim='idle')],[W(.75,1.1,3.3,1.0)]+crowd+[dict(type='glow',color='#ffb858',r=1.8,a=1,x=w['x']+.36*w['s'],y=1.2*w['s'],z=w['z']+.76*w['s'],keys=[K(0,vis=0),K(min(.72,.06+(-w['z']-5)/22*.6),vis=1)]) for w in crowd],mist=4,lit=True,lights=[dict(x=0,y=3,z=-6,i=60,d=34,decay=1,keys=[K(0,s=.15),K(.7,s=1)])],ambI=1.8,moon=1.6,fogD=.022,mistColor='#a07a4a',fadeOut=.88),'from':.40}]
sfx=[[0,.0,'rain'],[1,.55,'boom'],[2,.45,'whisper'],[3,.5,'zap'],[3,.72,'zap'],[3,.9,'zap'],[5,.45,'clunk'],[5,.6,'clunk'],[5,.75,'clunk'],[5,.9,'clunk'],[6,.29,'zap'],[6,.46,'boom'],[7,.66,'thunder'],[8,.05,'whisper'],[5,.02,'steps'],[10,.38,'ding'],[10,.46,'lamps']]
save('05-never-leave-the-light',dict(title='In This Town, You Never Leave the Light',voice='am_fenrir',speed=.93,mood='spooky',cine=True,ambience='rain',cast=cast,lines=lines,shots=sh,sfx=sfx))
