# Set 1: hemsire deskosu, yilbasi haftasi (mor duvar)
from ortak import *
def kur():
    temiz(); M={}
    duvar=mat('#6A56D9',.75); alt=mat('#4C3BB0',.7); beyaz=mat('#F7F5FF',.45,.2); koyu=mat('#2A1E6B',.5); ahsap=mat('#E9B273',.42,.35); lila=mat('#D9D1FF',.5,.2); sari=mat('#FBBF24',.35,.4); kirm=mat('#EF4444',.38,.4); yes=mat('#10B981',.4,.4); mavi=mat('#3B82F6',.38,.4); pem=mat('#F472B6',.4,.4); siyah=mat('#1E1B3A',.35,.4); metal=mat('#D7DBE6',.22,.0,1.)
    kutu((9,.1,5),(0,2.25,2),duvar,0,ad='d_duvar'); kutu((9,.05,1.05),(0,2.18,.52),alt,.01,ad='d_alt'); kutu((9,.09,.07),(0,2.16,1.07),beyaz,.015,ad='d_cita'); kutu((9,6,.1),(0,0,-.05),mat('#B9AEEF',.35,.2),0,ad='d_zemin')
    # takvim panosu
    X,Z=.20,1.98; Yp=2.14
    kutu((1.16,.06,1.06),(X,Yp,Z),beyaz,.05,6,ad='c_pano'); kutu((1.16,.075,.21),(X,Yp-.006,Z+.425),koyu,.045,6,ad='c_baslik'); yazi('ARALIK','Inter-Black',.135,(X,Yp-.05,Z+.422),mat('#FFFFFF',.4),.006,.002,aralik=1.12,ad='c_y')
    dolu=[sari,mavi,yes,pem]
    for g in range(1,32):
        k=g+0  # 1 Aralik 2026 Sali -> pzt=0
        i=k; sut=i%7; sat=i//7; x=X-.468+sut*.156; z=Z+.225-sat*.150
        if g==31:
            kutu((.140,.03,.128),(x,Yp-.045,z),mat('#FFFFFF',.4),.025,5,ad='c_31'); yazi('31','Inter-Black',.075,(x,Yp-.066,z),kirm,.006,.002,ad='c_31y')
        else:
            kutu((.140,.022,.128),(x,Yp-.040,z),lila,.025,5,ad='c_g'); yazi(str(g),'Inter-ExtraBold',.042,(x-.036,Yp-.054,z+.034),koyu,.002,.0,ad='c_gy'); kutu((.092,.02,.034),(x,Yp-.056,z-.026),dolu[(g*7+g//5)%4],.012,4,ad='c_ad')
    # kapi
    kx=-1.02; kutu((.98,.12,2.32),(kx,2.17,1.14),beyaz,.02,ad='d_kasa'); kutu((.82,.1,2.18),(kx,2.12,1.08),mat('#B7A8FF',.45,.25),.02,ad='d_kapi'); silindir(.17,.06,(kx,2.06,1.62),beyaz,.01,(90,0,0),ad='d_cam1'); silindir(.135,.07,(kx,2.055,1.62),mat('#FFE7A8',.2,.6,isik=.9),.005,(90,0,0),ad='d_cam2'); kure(.035,(kx+.32,2.03,1.05),metal,ad='d_kol')
    # saat
    sx,sz=-.72,2.62; silindir(.17,.07,(sx+.1,2.16,sz+.0),koyu,.015,(90,0,0),ad='d_s1'); silindir(.145,.08,(sx+.1,2.15,sz),beyaz,.01,(90,0,0),ad='d_s2')
    for a,l,w in((35,.075,.016),(-68,.11,.011)): r=math.radians(a); kutu((w,.012,l),(sx+.1+math.sin(r)*l/2,2.10,sz+math.cos(r)*l/2),siyah,.004,rot=(0,a,0),ad='d_ib')
    # isikli tel
    R=['#FFD166','#FF5D5D','#7CF5B2','#6FC3FF','#FFD166','#FF9BE1']; n=0
    for k in range(3):
        x0,x1=-2.2+k*1.5,-.7+k*1.5
        pts=[]
        for i in range(13):
            u=i/12; x=x0+(x1-x0)*u; z=2.88-.22*4*u*(1-u)+.02; pts.append((x,2.08,z))
            if i%2==1 or i==0: silindir(.014,.03,(x,2.08,z-.012),siyah,ad='d_t'); kure(.032,(x,2.08,z-.05),mat(R[n%6],.3,isik=5.),ad='d_amp',olc=(1,1,1.25),seg=24); n+=1
        c=bpy.data.curves.new('d_tel','CURVE'); c.dimensions='3D'; c.bevel_depth=.006; sp=c.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True
        for p,q in zip(sp.points,pts): p.co=(*q,1)
        o=bpy.data.objects.new('d_tel',c); bpy.context.collection.objects.link(o); c.materials.append(siyah)
    # tezgah
    kutu((3.4,.62,.085),(0,-.05,1.0),ahsap,.03,6,ad='t_ust'); kutu((3.3,.5,.95),(0,-.02,.5),mat('#EDE9FF',.5,.2),.02,ad='t_on')
    for i in range(23): kutu((.05,.03,.9),(-1.6+i*.145,-.285,.49),mat('#C4B8FF',.5,.2),.02,ad='t_cita')
    # esyalar: telefon, kalemlik, cay, agac, kagit
    kutu((.10,.19,.014),(.33,-.20,1.052),siyah,.012,6,(0,0,-14),ad='t_tel'); kutu((.086,.172,.004),(.33,-.20,1.0605),mat('#60A5FA',.2,isik=.8),.008,4,(0,0,-14),ad='t_ek')
    silindir(.052,.12,(-.47,-.12,1.10),pem,.01,ad='t_kalemlik')
    for dx,dy,r,h in((-.015,.01,'#FBBF24',.2),(.018,-.008,'#3B82F6',.22),(.0,.02,'#EF4444',.18)): silindir(.0085,h,(-.47+dx,-.12+dy,1.10+h/2),mat(r,.4,.3),.002,(dy*500,dx*500,0),v=24,ad='t_kalem')
    P=[(.0,.0),(.032,.0),(.036,.006),(.034,.02),(.026,.045),(.024,.055),(.031,.085),(.036,.105)]; cx,cy=-.27,-.22; cevir([(.0,.0),(.055,.0),(.062,.01),(.058,.013),(.0,.008)],(cx,cy,1.043),beyaz,ad='t_tabak'); cevir(P+[(.0345,.105),(.029,.085),(.0225,.055),(.0245,.045),(.032,.02),(.0,.008)],(cx,cy,1.052),mat('#FFFFFF',.03,cam=1.),ad='t_bardak'); cevir([(.0,.009),(.031,.02),(.0238,.045),(.0218,.055),(.0278,.082),(.0,.082)],(cx,cy,1.052),mat('#B4380A',.05,cam=.75),ad='t_cay')
    ax,ay=.62,-.05; silindir(.05,.07,(ax,ay,1.08),kirm,.01,ad='t_saksi')
    for i,(r,h,z) in enumerate(((.135,.17,1.19),(.108,.15,1.285),(.078,.13,1.375))): koni(r,.012,h,(ax,ay,z),mat('#0E9F6E',.6),.006,v=48,ad='t_agac')
    for i in range(16):
        a=i*2.4; z=1.14+i*.017; r=.128*(1-(z-1.12)/.36)+.012; kure(.0125,(ax+math.cos(a)*r,ay+math.sin(a)*r,z),mat(R[i%6],.3,isik=2.5),ad='t_top',seg=16)
    kure(.026,(ax,ay,1.465),mat('#FFD166',.3,isik=3.),ad='t_yildiz',seg=16)
    for i,(dx,r) in enumerate(((0,3),(.01,-4),(-.005,1.5))): kutu((.21,.29,.004),(.02+dx,-.16,1.046+i*.0045),beyaz,.002,2,(0,0,r),ad='t_kagit')
    # isik
    ortam('#8E86FF',.55); alan((-1.9,-2.6,3.4),(0,.4,1.4),1.6,190,'#FFF1DC'); alan((2.4,-2.2,2.4),(0,.6,1.3),1.8,70,'#C9D4FF'); alan((0,1.2,3.3),(0,2.2,2.0),1.2,34,'#FFE2B0'); alan((0,-3.2,1.2),(0,0,.8),2.,26,'#FFFFFF')
    return
KAM=((0,-4.3,1.72),(0,.3,1.62),2.12*1.1,4.55)
if __name__=='__main__':
    import time; K=sys.argv[1].rstrip('/')+'/'; os.makedirs(K,exist_ok=True); sec=sys.argv[2].split(',') if len(sys.argv)>2 else ['duvar','takvim','tezgah','yakin','t31']; kur(); k=kamera(*KAM)
    for a in sec:
        t=time.time()
        if a=='duvar': ayar(1188,2112,40,False,100,.03); cek(K+'duvar.png',goster=('d_',),saydam=False)
        if a=='takvim': ayar(1188,2112,40,True,100,.03); cek(K+'takvim.png',goster=('c_',),saydam=True)
        if a=='tezgah': ayar(1188,2112,40,True,100,.03); cek(K+'tezgah.png',goster=('t_',),saydam=True)
        if a in('yakin','t31'):
            kamera((.20,-1.2,1.98),(.20,2.1,1.98),1.24,3.3); ayar(1500,1380,48,True,100,.03)
            if a=='yakin': cek(K+'yakin.png',goster=('c_',),gizle=('c_31',),saydam=True)
            else: cek(K+'t31.png',goster=('c_31',),saydam=True)
        if a=='t31b': kamera((.20,-1.2,1.605),(.20,2.1,1.605),.185,3.27); ayar(880,820,64,True,100,.03); cek(K+'t31b.png',goster=('c_31',),saydam=True)
        print(a,round(time.time()-t,1),flush=True)
