# Nöbi: Nöbetik maskotu. Logodaki kepli "ö" harfinden doğdu; özgün tasarım.
import sys,math,bpy; sys.path.insert(0,'/home/claude/b3d')
from ortak import *
poz=sys.argv[1]; cik=sys.argv[2]; yz=int(sys.argv[3]) if len(sys.argv)>3 else 100
temiz(); ortam('#FFFFFF',.55)
MAV=mat('#1D4ED8',.32,.5); KOY=mat('#1E3A8A',.35,.4); BEY=mat('#FFFFFF',.4,.25); SAR=mat('#FBBF24',.3,.5); YES=mat('#10B981',.3,.5); LAC=mat('#0B1430',.18,.8); PAR=mat('#FFFFFF',.2,isik=1.5); YAN=mat('#93C5FD',.6); AGZ=mat('#0B1430',.4)
def cub(a,b,r,m,ad='cub'):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.use_fill_caps=True; s=c.splines.new('BEZIER'); P=[a]+b; s.bezier_points.add(len(P)-1)
    for q,p in zip(s.bezier_points,P): q.co=p; q.handle_left_type=q.handle_right_type='AUTO'
    o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); c.materials.append(m)
    for p in (P[0],P[-1]): kure(r*1.0,p,m,ad+'u')
    return o
# gövde: hafif basık küre; yüz beyaz oval (ö harfinin boşluğu)
kure(1,(0,0,1.45),MAV,'govde',(1.05,.86,1),160)
kure(1,(0,-.2,1.42),BEY,'yuz',(.9,.72,.8),200)
# gözler
for sx in(-1,1):
    kure(.135,(sx*.29,-.865,1.52),LAC,'goz',(.92,.45,1.25)); kure(.042,(sx*.29+.045,-.935,1.61),PAR,'par'); kure(.02,(sx*.29-.045,-.93,1.45),PAR,'par2')
    kure(.1,(sx*.52,-.775,1.27),YAN,'yanak',(1.1,.25,.62)).rotation_euler=(0,0,math.radians(sx*28))
if poz=='tamam': cub((-.15,-.905,1.27),[(0,-.915,1.2),(.15,-.905,1.27)],.026,AGZ,'agiz')
else:
    a=kure(.15,(0,-.86,1.25),AGZ,'agiz',(1,.4,.8)); d=kure(.085,(0,-.905,1.19),mat('#FBBF24',.5),'dil',(1,.3,.55))
    cub((-.17,-.9,1.3),[(0,-.915,1.285),(.17,-.9,1.3)],.022,AGZ,'dudak')
# kep: logodaki gibi beyaz, mavi şeritli, mavi artı
import mathutils
kp=[]
def kepp(o): kp.append(o); return o
def bant(r0,r1,z0,z1,m,ad,a0=200,a1=340,n=48,k=.05,d1=.10,d0=0):
    V=[];F=[]
    for i in range(n+1):
        t=math.radians(a0+(a1-a0)*i/n); u=abs(i/n-.5)*2; zt=z1-d1*u**2; zb=z0-d0*u**2
        for r,z in((r0,zb),(r1,zt),(r1-k,zt),(r0-k,zb)): V.append((r*math.cos(t),r*math.sin(t)*.86,z))
    for i in range(n):
        for j in range(4): a,b=i*4+j,i*4+(j+1)%4; F.append((a,b,b+4,a+4))
    F+= [(0,3,2,1),(n*4,n*4+1,n*4+2,n*4+3)]
    me=bpy.data.meshes.new(ad); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o); _=o.data.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    pah(o,.012,3); return o
kepp(bant(.66,.76,2.22,2.78,BEY,'kep')); kepp(bant(.684,.712,2.2,2.3,MAV,'kepalt',198,342,d1=0)); kepp(bant(.754,.774,2.705,2.8,MAV,'kepust',199,341,d0=.10)); _t=kepp(cevir([(0,2.52),(.5,2.5),(.6,2.36),(.6,2.22)],(0,0,0),BEY,'keptepe')); _t.scale=(1,.86,1)
kepp(kutu((.24,.05,.075),(0,-.665,2.54),MAV,.018)); kepp(kutu((.075,.05,.24),(0,-.665,2.54),MAV,.018))
bos=bpy.data.objects.new('kepbos',None); bpy.context.collection.objects.link(bos); bos.location=(0,0,2.2)
bpy.context.view_layer.update()
for o in kp: o.parent=bos; o.matrix_parent_inverse=bos.matrix_world.inverted()
bos.rotation_euler=(math.radians(-6),math.radians(9),0); bos.location=(.1,-.05,2.17)
# bacak + terlik
for sx in(-1,1):
    cub((sx*.34,0,.62),[(sx*.36,-.02,.2)],.12,KOY,'bacak'); kure(.24,(sx*.38,-.12,.13),BEY,'terlik',(.85,1.25,.55)); kure(.2,(sx*.38,-.12,.2),SAR,'bant',(.92,.9,.42))
# kollar
def el(p): kure(.165,p,MAV,'el')
if poz=='selam':
    cub((-.97,-.05,1.5),[(-1.32,-.12,1.75),(-1.42,-.2,2.2)],.095,MAV,'kol'); el((-1.42,-.2,2.28)); kure(.07,(-1.28,-.24,2.36),MAV,'bp',(1,1,1.4))
    cub((.98,-.05,1.35),[(1.36,-.45,1.02),(1.12,-1.02,.72)],.095,MAV,'kol2'); el((1.06,-1.1,.72))
    q=(1.06,-.86,1.06)
elif poz=='takvim':
    cub((-.97,-.1,1.3),[(-1.12,-.6,.86),(-.6,-1.02,.62)],.095,MAV,'kol'); el((-.55,-1.1,.6)); cub((.97,-.1,1.3),[(1.12,-.6,.86),(.6,-1.02,.62)],.095,MAV,'kol2'); el((.55,-1.1,.6))
else:
    cub((-.97,-.05,1.3),[(-1.25,-.15,1.0),(-1.0,-.45,.85)],.095,MAV,'kol'); el((-.95,-.5,.85)); cub((.98,-.05,1.45),[(1.32,-.25,1.6),(1.32,-.5,1.95)],.095,MAV,'kol2'); el((1.32,-.52,2.02)); cub((1.3,-.56,2.1),[(1.29,-.57,2.34)],.062,MAV,'bp')
def takvim(kon,s,rot):
    T=[]; T.append(kutu((1.0*s,.1*s,.86*s),(0,0,0),BEY,.05*s)); T.append(kutu((1.0*s,.115*s,.24*s),(0,-.004*s,.34*s),SAR,.05*s))
    for x in(-.28,.28): T.append(torus(.075*s,.022*s,(x*s,0,.47*s),KOY,(0,90,0)))
    for i in range(4):
        for j in range(3):
            on=(i,j)==(2,1); T.append(kutu((.15*s,.03*s,.13*s),((-.33+.22*i)*s,-.055*s,(.1-.17*j)*s),YES if on else mat('#DBEAFE',.5),.02*s))
    T.append(cub((.06*s,-.09*s,-.07*s),[(.1*s,-.09*s,-.11*s),(.18*s,-.09*s,-.02*s)],.016*s,BEY,'tik'))
    b=bpy.data.objects.new('tb',None); bpy.context.collection.objects.link(b)
    for o in bpy.data.objects:
        if o.name.startswith('tiku'): T.append(o)
    for o in set(T): o.parent=b
    b.location=kon; b.rotation_euler=[math.radians(r) for r in rot]
if poz=='takvim': takvim((0,-1.12,.62),.84,(-6,0,0))
if poz=='selam': takvim((1.0,-1.0,.99),.6,(-4,8,-10))
kamera((0,-9,1.95),(0,0,1.42),dikey_m=3.35,uzak=9)
alan((-4,-5,6),(0,0,1.4),3.5,520); alan((5,-4,3),(0,0,1.3),4,170,'#DBEAFE'); alan((1,5,5),(0,0,1.8),3,330,'#93C5FD')
ayar(1200,1200,96,True,yz); cek(cik)
