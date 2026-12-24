# Nöbi: Nöbetik maskotu. Logodaki kepli "ö" harfinden doğdu; özgün tasarım.
import sys,math,bpy; sys.path.insert(0,'/home/claude/b3d')
from ortak import *
poz=sys.argv[1]; cik=sys.argv[2]; yz=int(sys.argv[3]) if len(sys.argv)>3 else 100
import mathutils
# Hareketli: maskot.py <poz> <klasör> <yüzde> hareket <kare sayısı>  (kareler k000.png...; sorunsuz döngü)
hareket=len(sys.argv)>4 and sys.argv[4]=='hareket'; KARE=int(sys.argv[5]) if len(sys.argv)>5 else 24
SN=lambda x:math.sin(2*math.pi*x); T0=0.
def kur(t):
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
    kirp=.12 if hareket and poz in('selam','kalp') and .44<=t<.52 else 1
    kapali={'uyku':-1,'kutlama':1,'kalp':1 if not hareket else 0}.get(poz,0); bk=(.05,.05) if poz=='dusun' else (.06,.01) if poz=='isaret' else (0,0)
    for sx in(-1,1):
        if kapali: Q=[(sx*.29-.13*math.cos(math.pi*n/6),-.885,1.49+(.05 if kapali<0 else 0)+kapali*.1*math.sin(math.pi*n/6)) for n in range(7)]; cub(Q[0],Q[1:],.032,LAC,'goz')
        else:
            kure(.135,(sx*.29+bk[0],-.865,1.52+bk[1]),LAC,'goz',(.92,.45,1.25*kirp))
            if kirp==1: kure(.042,(sx*.29+.045+bk[0],-.935,1.61+bk[1]),PAR,'par'); kure(.02,(sx*.29-.045+bk[0],-.93,1.45+bk[1]),PAR,'par2')
        kure(.1,(sx*.52,-.775,1.27),YAN,'yanak',(1.1,.25,.62)).rotation_euler=(0,0,math.radians(sx*28))
    if poz in('tamam','isaret','kahve','saat'): cub((-.15,-.905,1.27),[(0,-.915,1.2),(.15,-.905,1.27)],.026,AGZ,'agiz')
    elif poz=='dusun': cub((-.08,-.915,1.23),[(.02,-.92,1.25),(.11,-.91,1.22)],.026,AGZ,'agiz')
    elif poz=='uyku': kure(.062+.014*SN(t),(0,-.895,1.25),AGZ,'agiz',(1,.4,1.1))
    else:
        a=kure(.15,(0,-.86,1.25),AGZ,'agiz',(1,.4,.8)); d=kure(.085,(0,-.905,1.19),mat('#FBBF24',.5),'dil',(1,.3,.55))
        cub((-.17,-.9,1.3),[(0,-.915,1.285),(.17,-.9,1.3)],.022,AGZ,'dudak')
    # kep: logodaki gibi beyaz, mavi şeritli, mavi artı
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
    KON=[]
    def bel(sx): cub((sx*.97,-.05,1.3),[(sx*1.28,-.15,1.02),(sx*.98,-.5,.85)],.095,MAV,'kol'); el((sx*.93,-.54,.85))
    if poz=='selam':
        w=.17*SN(2*t) if hareket else 0; cub((-.97,-.05,1.5),[(-1.3,-.12,1.75),(-1.36+w,-.2,2.2)],.095,MAV,'kol'); el((-1.36+w*1.1,-.2,2.28)); kure(.07,(-1.22+w*1.15,-.24,2.36),MAV,'bp',(1,1,1.4))
        cub((.98,-.05,1.35),[(1.36,-.45,1.02),(1.12,-1.02,.72)],.095,MAV,'kol2'); el((1.06,-1.1,.72))
        q=(1.06,-.86,1.06)
    elif poz=='takvim':
        cub((-.97,-.1,1.3),[(-1.12,-.6,.86),(-.6,-1.02,.62)],.095,MAV,'kol'); el((-.55,-1.1,.6)); cub((.97,-.1,1.3),[(1.12,-.6,.86),(.6,-1.02,.62)],.095,MAV,'kol2'); el((.55,-1.1,.6))
    elif poz=='kahve':
        bel(-1); cub((.97,-.1,1.35),[(1.25,-.6,1.05),(.86,-1.05,.9)],.095,MAV,'kol2'); el((.8,-1.1,.9)); KH=mat('#FFFFFF',.25,.5)
        cevir([(0,.0),(.2,.0),(.235,.03),(.25,.42),(.225,.42),(.21,.36),(0,.36)],(.62,-1.28,.76),KH,'fincan'); cevir([(.2375,.1),(.246,.1),(.254,.25),(.245,.25)],(.62,-1.28,.76),MAV,'fserit'); cevir([(0,.375),(.214,.375)],(.62,-1.28,.76),mat('#1E3A8A',.2,.6),'kahve'); torus(.1,.03,(.36,-1.28,.97),KH,(90,0,0))
        for x,h in((-.07,.0),(.07,.07)): cub((.62+x,-1.28,1.24+h),[(.66+x,-1.28,1.32+h),(.6+x,-1.28,1.4+h)],.018,mat('#BFDBFE',.6),'buhar')
    elif poz=='uyku':
        for sx in(-1,1): cub((sx*.95,-.1,1.2),[(sx*1.1,-.5,.92),(sx*.42,-.98,.82)],.095,MAV,'kol'); el((sx*.28,-1.0,.82))
        for n in range(3):
            f=(t+n/3)%1 if hareket else (.1,.48,.9)[n]; b=(.12+.15*f)*min(1,f*5,(1-f)*5+(0 if hareket else 1)); x,z=.92+.55*f+.04*SN(f*2),2.05+1.02*f
            if b>.02:
                for u,v in(((-1,1),(1,1)),((1,1),(-1,-1)),((-1,-1),(1,-1))): cub((x+u[0]*b/2,-.35,z+u[1]*b/2),[(x+v[0]*b/2,-.35,z+v[1]*b/2)],b*.13,MAV,'zz')
    elif poz=='kutlama':
        w=.08*SN(2*t) if hareket else 0
        for sx in(-1,1): cub((sx*.95,-.05,1.55),[(sx*1.25,-.12,1.85),(sx*(1.2+w),-.2,2.3)],.095,MAV,'kol'); el((sx*(1.2+w),-.2,2.38))
        import random; R=random.Random(7); RK=[SAR,YES,MAV,mat('#93C5FD',.4)]
        for n in range(46):
            x=R.uniform(-1.72,1.72); f0=R.random(); f=(f0+t)%1 if hareket else f0; z=3.2-3.3*f; y=R.uniform(.5,.9) if abs(x)<1.1 else R.uniform(-1.1,-.3); d=R.randint(1,2)*360*(t if hareket else 0); a0=[R.uniform(0,360) for _ in range(3)]; bb=min(1,f*8,(1-f)*8)
            KON.append(kutu((.15*bb+.002,.02,.095*bb+.002),(x,y,z),RK[n%4],.004,rot=(a0[0]+d,a0[1],a0[2]+d),ad='konf'))
    elif poz=='dusun':
        cub((-.97,-.1,1.2),[(-1.05,-.6,.88),(-.2,-1.02,.78)],.095,MAV,'kol'); el((-.1,-1.05,.78)); cub((.97,-.1,1.25),[(1.12,-.65,.9),(.42,-1.02,.92)],.095,MAV,'kol2'); el((.36,-1.02,1.0)); cub((.3,-1.04,1.06),[(.24,-1.02,1.17)],.055,MAV,'bp')
        cub((1.05,-.2,2.52),[(1.1,-.2,2.68),(1.27,-.2,2.74),(1.42,-.2,2.6),(1.36,-.2,2.44),(1.25,-.2,2.33),(1.24,-.2,2.2)],.055,SAR,'soru'); kure(.07,(1.24,-.2,2.0),SAR,'soru')
    elif poz=='kalp':
        o=1+.11*max(0,SN(2*t))**2 if hareket else 1
        for sx in(-1,1): cub((sx*.97,-.1,1.25),[(sx*1.15,-.6,.88),(sx*.5,-1.05,.62)],.095,MAV,'kol'); el((sx*.44,-1.14,.6))
        V=[];F=[];N=96;M=14   # tombul kalp: iç içe halkalar
        for yn in(-1,1):
            for m in range(M+1):
                e=math.sin(math.pi/2*m/M)
                for n in range(N): a=2*math.pi*n/N; V.append((16*math.sin(a)**3*.0225*e,yn*.17*math.sqrt(max(0,1-e*e)),(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)+2)*.0225*e))
        for y in(0,1):
            for m in range(M):
                for n in range(N): b=y*(M+1)*N; q=(b+m*N+n,b+m*N+(n+1)%N,b+(m+1)*N+(n+1)%N,b+(m+1)*N+n); F.append(q if y else q[::-1])
        me=bpy.data.meshes.new('kalp'); me.from_pydata(V,[],F); me.update(); h=bpy.data.objects.new('kalp',me); bpy.context.collection.objects.link(h); me.materials.append(SAR); h.location=(0,-1.3,.68); h.scale=(o,o,o)
        for q in me.polygons: q.use_smooth=True
    elif poz=='saat':
        for sx in(-1,1): cub((sx*.97,-.1,1.25),[(sx*1.16,-.6,.88),(sx*.56,-1.05,.62)],.095,MAV,'kol'); el((sx*.5,-1.12,.6))
        silindir(.43,.16,(0,-1.2,.66),KOY,.04,(90,0,0)); silindir(.355,.17,(0,-1.215,.66),BEY,.01,(90,0,0))
        for n in range(12): a=math.radians(30*n); kure(.026 if n%3 else .04,(.285*math.sin(a),-1.3,.66+.285*math.cos(a)),KOY if n%3 else MAV,'nk',(1,.4,1))
        cub((0,-1.315,.66),[(-.155,-1.315,.75)],.026,LAC,'ib'); cub((0,-1.325,.66),[(0,-1.325,.89)],.02,LAC,'ib'); kure(.04,(0,-1.32,.66),SAR,'gb')
        for sx in(-1,1): kure(.12,(sx*.24,-1.2,1.07),SAR,'zil',(1,.8,.7))
    elif poz=='isaret':
        bel(-1); cub((.98,-.05,1.45),[(1.15,-.35,1.6),(1.27,-.55,1.72)],.095,MAV,'kol2'); el((1.3,-.58,1.75)); cub((1.38,-.6,1.79),[(1.57,-.64,1.88)],.06,MAV,'bp')
    elif poz=='duyuru':
        bel(-1); cub((.97,-.1,1.3),[(1.2,-.55,1.05),(.88,-.98,1.0)],.095,MAV,'kol2'); el((.82,-1.04,1.0))
        yon=mathutils.Vector((.78,-.42,.36)).normalized(); q=yon.to_track_quat('Z','Y'); P0=mathutils.Vector((.5,-1.08,1.06))
        for pr,m in(([(0,0),(.09,0),(.1,.12),(.3,.62),(.345,.62),(.345,.66),(.3,.66),(.26,.6),(0,.2)],BEY),([(.3,.59),(.36,.59),(.36,.68),(.3,.68)],SAR),([(0,-.05),(.1,-.05),(.11,.07),(.0,.07)],SAR)):
            o=cevir(pr,P0,m,'megafon'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q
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
    # gövde hareketi (konfeti dışında her şey)
    kok=bpy.data.objects.new('kok',None); bpy.context.collection.objects.link(kok)
    for o in list(bpy.data.objects):
        if o is not kok and o.parent is None and o not in KON and not o.name.startswith('zz'): o.parent=kok
    zp,ez,eg=0,0,0
    if hareket:
        if poz=='kutlama': h=abs(math.sin(2*math.pi*t)); zp=.2*h; ez=-.05*(1-h)**3
        elif poz=='uyku': ez=.022*SN(t); eg=2.5*SN(t)
        elif poz=='selam': eg=2.2*SN(t); ez=.012*SN(2*t)
        else: ez=.018*SN(2*t); eg=1.5*SN(t)
    elif poz=='kutlama': zp=.12
    elif poz in('dusun','uyku'): eg=4
    kok.location=(0,0,zp); kok.scale=(1-ez*.5,1-ez*.5,1+ez); kok.rotation_euler=(0,math.radians(eg),0)
    kamera((0,-9,1.95),(0,0,1.42),dikey_m=3.35 if poz in('selam','takvim','tamam','kahve','kalp','saat') and not hareket else 3.75,uzak=9)
    alan((-4,-5,6),(0,0,1.4),3.5,520); alan((5,-4,3),(0,0,1.3),4,170,'#DBEAFE'); alan((1,5,5),(0,0,1.8),3,330,'#93C5FD')
    ayar(1200,1200,48 if hareket else 96,True,yz,esik=.05 if hareket else .02)
if hareket:
    import os; os.makedirs(cik,exist_ok=True)
    for i in range(KARE): kur(i/KARE); cek(f'{cik}/k{i:03d}.png')
else: kur(0); cek(cik)
