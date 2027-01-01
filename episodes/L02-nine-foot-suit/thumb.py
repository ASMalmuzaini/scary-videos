import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../../long']
from tailor import *; import cv2
S['boil']=1; t=.4; sf=C.ImageSurface(C.FORMAT_RGB24,1280,720); c=C.Context(sf); S['k']=2/3; c.scale(2/3,2/3)
rect(c,0,0,1920,1080,(.30,.04,.07))
for i in range(14): brush(c,[(i*150,-40),(i*150+20,540),(i*150+4,1120)],62,(.16,.02,.04),.9,t0=.8,t1=1); brush(c,[(i*150+66,-40),(i*150+84,540),(i*150+70,1120)],34,(.62,.14,.13),.7,t0=.8,t1=1)
glow(c,620,480,950,(1,.55,.25),.55); rect(c,1000,0,920,1080,lin(900,0,1400,0,(0,(.03,.01,.03,0)),(1,(.03,.01,.03,.80))))
zig(c,[(580,1250),(600,1060),(570,900)],330,t,4); chead(c,570,470,1.28,t,.10,.95)
tapeline(c,[(-60,960),(560,860),(1060,930),(1300,1120)],84)
lhand(c,150,850,2.1,-.15,t,1.8,-1,.15); lhand(c,985,930,1.8,.22,t,1.5,1,.13)
for l,y,z,cc in(('HE WANTS',200,150,(1,1,.95)),('TO FIT',430,250,(1,.82,.22))): txt(c,l,1420,y,z,cc,edge=40,rot=-.03)
bust(c,1590,800,.52,'vest'); toby(c,1590,800,.52,t,look=(-.8,-.3),mouth='open',mo=.2,brow=1,pr=13)
sf.flush(); a=np.frombuffer(sf.get_data(),np.uint8).reshape(720,1280,4)[:,:,:3].copy(); cv2.imwrite(D+'/../../channel/thumbs/L02-thumbnail.jpg',a,[1,93])
