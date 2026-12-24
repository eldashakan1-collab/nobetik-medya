# 3D esyalar (saydam zemin, tek tek). bl/bin/python esya.py cikti_klasoru ad1,ad2,...
from yazi3d import *
import random
def bez(a,b,n=24): return [(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,a[2]+(b[2]-a[2])*i/n) for i in range(n+1)]
def boru(P,r,m,ad='boru',kapali=False,uc=None):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True; sp=c.splines.new('NURBS'); sp.points.add(len(P)-1); sp.use_endpoint_u=True; sp.use_cyclic_u=kapali; sp.order_u=4
    for p,q in zip(sp.points,P): p.co=(*q,1)
    if uc:
        for p,u in zip(sp.points,uc): p.radius=u
    o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def mesh(): return [o for o in bpy.context.scene.objects if o.type in('MESH','CURVE','FONT')]
def sapka(r1,r2,pon,ser=0):
    a=mat(r1,.35,.5,isik=.08); b=mat(r2,.35,.5,isik=.08); n=9; R=.42; Hh=1.15
    for i in range(n):
        z0,z1=Hh*i/n,Hh*(i+1)/n; koni(R*(1-z0/Hh)+.004,R*(1-z1/Hh)+.004,Hh/n,(0,0,(z0+z1)/2),a if i%2==0 else b,v=72,ad='s')
    P=[(R*1.02*math.cos(2*math.pi*i/40),R*1.02*math.sin(2*math.pi*i/40),.02) for i in range(40)]; torus(R*1.01,.045,(0,0,.03),mat(pon,.7,isik=.1),ad='kenar')
    random.seed(ser)
    for i in range(70):
        u,v=random.uniform(-1,1),random.uniform(0,2*math.pi); s=math.sqrt(1-u*u); kure(random.uniform(.035,.06),(s*math.cos(v)*.10,s*math.sin(v)*.10,Hh+.02+u*.10),bpy.data.materials.get('pn') or mat(pon,.8,isik=.12,ad='pn'),seg=14,ad='pon')
    for i in range(26):                      # kenar tuyleri
        q=2*math.pi*i/26; kure(.06,(R*1.02*math.cos(q),R*1.02*math.sin(q),.035),bpy.data.materials['pn'],seg=14,ad='pon')
def pasta():
    kek=mat('#F9A8D4',.35,.35,sss=.15); bey=mat('#FFFDF7',.35,.4,sss=.1); tab=mat('#FFFFFF',.2,.6); sar=mat('#FBBF24',.35,.4)
    cevir([(0,.0),(.35,.0),(.40,.05),(1.15,.09),(1.20,.13),(1.12,.13),(.0,.10)],(0,0,0),tab,ad='tabak'); cevir([(0,.10),(.90,.10),(.94,.14),(.94,.62),(.88,.68),(0,.68)],(0,0,0),kek,ad='alt'); cevir([(0,.66),(.56,.66),(.60,.70),(.60,1.10),(.55,1.16),(0,1.16)],(0,0,0),bey,ad='ust')
    random.seed(4)
    for (R,z,m,n) in ((.94,.66,bey,17),(.60,1.14,kek,12)):
        torus(R-.03,.055,(0,0,z),m,ad='krem')
        for i in range(n): q=2*math.pi*i/n; h=random.uniform(.09,.27); silindir(.052,h,(math.cos(q)*(R+.008),math.sin(q)*(R+.008),z-h/2),m,.0,v=18,ad='damla'); kure(.053,(math.cos(q)*(R+.008),math.sin(q)*(R+.008),z-h),m,seg=18,ad='damla')
    for i in range(20): q=2*math.pi*i/20; kure(.062,(math.cos(q)*.955,math.sin(q)*.955,.135),bey,seg=18,ad='inci')
    R=['#FBBF24','#3B82F6','#10B981','#EF4444','#8B5CF6']
    for i in range(60):
        q=random.uniform(math.pi,2*math.pi); z=random.uniform(.22,.52); kutu((.07,.022,.022),(math.cos(q)*.945,math.sin(q)*.945,z),mat(R[i%5],.4,.3),.008,2,(0,random.uniform(0,180),math.degrees(q)+90),ad='seker')
    for i,x in enumerate((-.33,-.11,.11,.33)):
        y=-.16 if i in(0,3) else -.26; c=['#3B82F6','#FBBF24','#10B981','#EF4444'][i]; silindir(.035,.40,(x,y,1.34),mat(c,.35,.4),.006,v=24,ad='mum'); silindir(.006,.06,(x,y,1.56),mat('#222222'),v=8,ad='fitil'); cevir([(0,0),(.034,.045),(.036,.075),(.020,.135),(0,.20)],(x,y,1.565),mat('#FFB020',.4,isik=9.),ad='alev',v=24); cevir([(0,.02),(.016,.05),(.0,.11)],(x,y-.03,1.565),mat('#FFF6C2',.4,isik=14.),ad='alev2',v=18)
def kavanoz():
    cam=mat('#EAF2FF',.02,cam=1.); cevir([(0,.0),(.42,.0),(.50,.06),(.52,.16),(.52,.72),(.46,.86),(.40,.92),(.40,1.02),(.43,1.04),(.43,1.07),(.375,1.07),(.375,.93),(.43,.85),(.49,.71),(.49,.17),(.47,.09),(.40,.04),(0,.04)],(0,0,0),cam,ad='kav')
    random.seed(2); C=['#FFFFFF','#FDE68A','#FBCFE8','#BFDBFE','#FFFFFF']
    for i in range(64):
        r=.38*math.sqrt(random.random()); q=random.uniform(0,2*math.pi); z=.10+i*.0085; o=kutu((.22,.13,.03),(r*math.cos(q),r*math.sin(q),z),mat(C[i%5],.6,isik=.35),.006,2,(random.uniform(-25,25),random.uniform(-25,25),random.uniform(0,180)),ad='kagit')
    kutu((.56,.02,.24),(0,-.525,.44),mat('#7C3AED',.4,.3,isik=.1),.05,6,ad='etiket'); yazi('KURA','Inter-Black',.17,(0,-.542,.435),mat('#FFFFFF',.4,isik=.3),.006,.002,aralik=1.08,ad='ety')
    kutu((.24,.12,.016),(.12,-.05,1.10),mat('#FFFFFF',.6,isik=.15),.004,2,(38,-24,12),ad='kagit'); kutu((.22,.12,.016),(-.14,.02,1.06),mat('#FDE68A',.6,isik=.12),.004,2,(-20,38,-20),ad='kagit')
def duman(ser=1):
    random.seed(ser); m=mat('#F4F1FF',.95); mb=bpy.data.metaballs.new('duman'); mb.resolution=.09; mb.render_resolution=.045; mb.threshold=.25; o=bpy.data.objects.new('duman',mb); bpy.context.collection.objects.link(o); mb.materials.append(m)
    for i in range(15):
        q=2*math.pi*i/11+random.uniform(-.2,.2); r=random.uniform(.55,.80) if i<11 else random.uniform(0,.35); e=mb.elements.new(); e.co=(math.cos(q)*r*1.08,random.uniform(-.15,.15),math.sin(q)*r*.84); e.radius=random.uniform(.56,.86)*(1 if i<11 else 1.25)
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    for p in o.data.polygons: p.use_smooth=True
def konfeti(renk,ser):
    random.seed(ser); b=random.choice((0,1)); m=mat(renk,.3,.6,isik=.12)
    if ser%3==0: kutu((.5,.02,.30),(0,0,0),m,.01,2,(random.uniform(-30,30),random.uniform(-40,40),random.uniform(-30,30)),ad='k')
    elif ser%3==1: P=[(math.cos(i*.55)*.13,math.sin(i*.55)*.13,-.5+i*.028) for i in range(38)]; boru(P,.032,m,ad='k')
    else: silindir(.2,.03,(0,0,0),m,.01,(random.uniform(50,120),random.uniform(-30,30),0),ad='k')
U={'sapka1':(lambda:sapka('#FBBF24','#7C3AED','#FFFFFF',1),300,(-12,0,0)),'sapka2':(lambda:sapka('#EF4444','#FFFFFF','#FBBF24',2),300,(-12,0,0)),'sapka3':(lambda:sapka('#10B981','#FDE047','#F472B6',3),300,(-12,0,0)),'sapka4':(lambda:sapka('#3B82F6','#FFFFFF','#FB7185',4),300,(-12,0,0)),
 'pasta':(pasta,640,(14,0,0)),'kavanoz':(kavanoz,420,(9,0,0)),'duman1':(lambda:duman(1),620,(0,0,0)),'duman2':(lambda:duman(7),620,(0,0,0))}
for i,c in enumerate(('#FBBF24','#EF4444','#10B981','#3B82F6','#F472B6','#FFFFFF')):
    for j in range(2): U[f'konf{i}{j}']=((lambda c=c,k=i*2+j:konfeti(c,k)),64,(0,0,0))
if __name__=='__main__':
    K=sys.argv[1].rstrip('/')+'/'; os.makedirs(K,exist_ok=True)
    for ad in (sys.argv[2].split(',') if len(sys.argv)>2 else U):
        t=time.time(); temiz(); f,en,eg=U[ad]; f(); T=mesh(); kok(T,eg); w,h,D=cerceve(T,en,.03); isiklar(D*.62); ayar(w,h,48 if en>100 else 24,True,100,.03); cek(K+ad+'.png'); print(ad,w,h,round(time.time()-t,1),flush=True)
