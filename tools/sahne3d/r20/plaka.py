# r20 "Bu ışık parmağında ne arıyor?" plakaları: dış görünüş (kapalı/açık ışık, ekran) ve parmağın içi (kesit, damar, hücreler). 200 px = 1 birim
import sys,os,math
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU+'..')
from ortak import *
BU=os.path.dirname(os.path.abspath(__file__))+'/'
Z=lambda px,py:((px-540)/200,(960-py)/200)
def egri(P,y,kal,m,pah=.03,ad='e'):               # kapalı 2B şekil (px) -> kalın levha; ön yüzü y
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=kal/2; c.bevel_depth=pah; c.bevel_resolution=5; s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
    for p,(a,b) in zip(s.points,P): x,z=Z(a,b); p.co=(x,z,0,1)
    o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); o.rotation_euler=(math.radians(90),0,0); o.location=(0,y+kal/2,0); c.materials.append(m); return o
def parmak(us,al,uc,x0=-260,n=40):                # üst y, alt y, uç x: yarı elips uçlu parmak
    cy=(us+al)/2; ry=(al-us)/2; rx=ry*1.18; P=[(x0,al),(x0,us)]
    for i in range(n+1): a=-math.pi/2+math.pi*i/n; P.append((uc-rx+rx*max(0,math.cos(a))**.92,cy+ry*math.sin(a)))
    return P
def boru(P,r,y,m,ad,r1=None):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=12; s=c.splines.new('POLY'); s.points.add(len(P)-1)
    for i,(p,(a,b)) in enumerate(zip(s.points,P)): x,z=Z(a,b); p.co=(x,y,z,1); p.radius=r if r1 is None else r+(r1-r)*max(0,(i/(len(P)-1)-.72)/.28)
    o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); c.materials.append(m); c.use_fill_caps=True; return o
def damar_yol(n=80):                              # soldan gelir, uçta tırnak yatağına kıvrılır
    O=[]
    P0,P1,P2,P3=(660,1158),(850,1158),(905,1050),(850,905)
    for i in range(n): O.append((-200+860*i/n,1158))
    for i in range(41): t=i/40; O.append(tuple((1-t)**3*P0[k]+3*(1-t)**2*t*P1[k]+3*(1-t)*t*t*P2[k]+t**3*P3[k] for k in(0,1)))
    return O
def dis():
    temiz(); ortam('#16224A',.55); ay=mat('#1E3A8A',.32,.5); be=mat('#F4F7FF',.3,.5); ek=mat('#05070F',.15,.8)
    ten=mat('#E9A987',.45,.1,sss=.25); nt=ten.node_tree; b=nt.nodes['Principled BSDF']
    # ışık parmağın içinden sızar: x çevresinde kırmızı parıltı
    g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],s.inputs[0])
    f=nt.nodes.new('ShaderNodeMath'); f.operation='SUBTRACT'; f.inputs[1].default_value=.55; nt.links.new(s.outputs[0],f.inputs[0])
    q=nt.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; nt.links.new(f.outputs[0],q.inputs[0]); nt.links.new(f.outputs[0],q.inputs[1])
    r=nt.nodes.new('ShaderNodeMath'); r.operation='MULTIPLY'; r.inputs[1].default_value=-.75; nt.links.new(q.outputs[0],r.inputs[0])
    e=nt.nodes.new('ShaderNodeMath'); e.operation='EXPONENT'; nt.links.new(r.outputs[0],e.inputs[0])
    k=nt.nodes.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=0; nt.links.new(e.outputs[0],k.inputs[0]); nt.links.new(k.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=lin('#FF1E10')
    R=1.02; pr=[(R*.98,-9),(R*1.0,-3.2),(R*1.05,-2.4),(R*.98,-1.3),(R*1.0,0)]+[(R*math.cos(a),1.15*R*math.sin(a)) for a in [math.pi/2*i/24 for i in range(1,25)]]
    p=cevir(pr,(1.35,0,-.35),ten,'parmak',96); p.rotation_euler=(0,math.radians(90),0)
    # mandal
    kutu((3.5,2.5,.95),(.75,0,1.12),ay,.26,8,ad='ust'); kutu((3.2,2.2,.10),(.75,0,1.60),be,.05,5,ad='ustb'); kutu((3.5,2.5,.80),(.75,0,-1.72),ay,.26,8,ad='alt')
    kutu((.62,2.3,2.4),(2.62,0,-.3),ay,.24,8,ad='mentese')
    kutu((2.6,1.62,.10),(.75,0,1.655),ek,.05,5,ad='ekran')
    Y=mat('#7CF5FF',.3,isik=5.); K=mat('#FF5A4D',.3,isik=5.)
    # ekran yazısı (üstte, kameraya dönük)
    a0=yazi('– –','Inter-ExtraBold',1.05,(.55,0,1.73),Y,.01,.002,rot=(0,0,0),ad='y0'); a1=yazi('98','Inter-ExtraBold',1.15,(.45,-.02,1.73),Y,.01,.002,rot=(0,0,0),ad='y1'); a2=yazi('%','Inter-ExtraBold',.50,(1.62,.22,1.73),Y,.01,.002,rot=(0,0,0),ad='y1b')
    # zemin
    kutu((60,60,.2),(0,0,-3.6),mat('#1B2C66',.95),0,ad='zemin'); kutu((80,.2,60),(0,16,0),mat('#1B2C66',.95),0,ad='duvar')
    alan((-5,-7,8),(0,0,0),4,900,'#FFE9D2'); alan((6,-3,6),(0,0,0),3,420,'#7FA8FF'); alan((0,7,5),(0,0,0),5,500,'#5B7BFF')
    n=[nokta((.55,-1.25,-.35),0,'#FF1E10',.3),nokta((-.9,-1.3,-.9),0,'#FF1E10',.4)]
    kamera((-3.0,-15,8.2),(.25,0,-.15),dikey_m=11.4,uzak=17.3); ayar(1296,2304,int(os.environ.get('OR','90')))
    for ad,isi,ek_ in (('dis-kapali',0,'y0'),('dis-acik',1,'y0'),('dis-98',1,'y1')):
        k.inputs[1].default_value=1.15*isi
        for l in n: l.data.energy=34*isi
        cek(BU+'e/'+ad+'.png',gizle=('y1',) if ek_=='y0' else ('y0',))
def isik_kesit(): ortam('#C9D6FF',.42); alan((-4,-9,7),(0,0,0),5,900,'#FFF1E0'); alan((6,-8,-2),(0,0,0),5,330,'#9FBCFF')
def kam2(w=1296,h=2304): 
    c=kamera((0,-20,0),(0,0,0)); c.data.type='ORTHO'; c.data.ortho_scale=h/200; ayar(w,h,int(os.environ.get('OR','90')))
def kesit():
    temiz(); isik_kesit(); ay=mat('#1E3A8A',.35,.4); koy=mat('#0E1D55',.5)
    kutu((20,.2,20),(0,2.6,0),mat('#142250',.7),0,ad='arka')
    F=lambda d,x=0:parmak(790+d,1298-d,985-d-x)
    egri(F(0),0,1.6,mat('#F0B08E',.5,.15,sss=.1),.05,'deri'); egri(F(26),-.10,1.6,mat('#F7CBB0',.55,.1),.02,'deri2'); egri(F(44),-.13,1.6,mat('#EE8F7B',.5,.2),.03,'doku')
    import random; random.seed(4)
    yg=mat('#F4A58C',.45,.35)
    def ic(px,py): 
        cy=1044; return px<800 or ((px-800)/150)**2+((py-cy)/190)**2<1
    K=[]
    for n in range(9000):                         # yumuşak doku: eşit dağılmış yastıkçıklar
        px,py=random.uniform(-150,948),random.uniform(850,1246)
        if not ic(px,py) or (px<500 and 868<py<1040) or (py>1050 and px<900) or any((px-a)**2+(py-b)**2<34**2 for a,b in K): continue
        K.append((px,py)); x,z=Z(px,py); kure(random.uniform(21,25)/200,(x,-.90,z),yg,'yag',(1,.30,1),20)
    egri(parmak(884,1026,470),-.30,1.6,mat('#F3E7D0',.5,.25),.08,'kemik'); egri(parmak(916,994,436),-.36,1.6,mat('#E2C9A0',.7),.04,'ilik')
    # tırnak: üstte ince, uca doğru hafif taşar
    N=[(420,792)]+[(420+i*14,792-20-6*math.sin(i/40*math.pi)+ (i/40)**4*26) for i in range(41)]+[(1006,806)]+[(980-i*14,803+(1-i/40)**4*18) for i in range(41)]
    egri(N,-.25,1.7,mat('#FBE3DC',.15,.9),.02,'tirnak')
    # mandalın çeneleri (kesik görünür)
    for y0,y1 in ((560,752),(1322,1500)):
        x0,z0=Z(610,(y0+y1)/2); kutu((4.5,2.4,(y1-y0)/200),(x0,.2,z0),ay,.22,8,ad='cene'); kutu((3.9,.1,(y1-y0)/200-.42),(x0,-1.0,z0),koy,.05,4,ad='cene2')
    x0,z0=Z(1050,1030); kutu((.42,2.2,3.2),(x0,.25,z0),ay,.16,8,ad='arkac')
    g=mat('#C9D4EE',.25,.8,metal=.6); x,z=Z(620,740); kutu((.95,.5,.26),(x,-1.15,z),g,.08,5,ad='led'); 
    x,z=Z(620,1334); kutu((1.25,.5,.26),(x,-1.15,z),g,.08,5,ad='alici'); kutu((.95,.1,.12),(x,-1.42,z+.05),mat('#0A1230',.2,.9),.03,3,ad='alici2')
    kam2(); cek(BU+'e/kesit.png')
def damar():
    temiz(); isik_kesit(); Y=damar_yol(); boru(Y,.45,0,mat('#C4232B',.35,.5),'duvar',.13); boru(Y,.375,-.22,mat('#6E0C18',.55),'ic',.09)
    kam2(); cek(BU+'e/damar.png',saydam=True)
def hucre():
    for ad,re,ko,o2 in (('oksi','#F0392F','#C01E1C',1),('koyu','#7A1840','#561030',0)):
        temiz(); isik_kesit(); 
        pr=[(0,.13),(.25,.15),(.5,.27),(.72,.33),(.9,.25),(1.,0),(.9,-.25),(.72,-.33),(.5,-.27),(.25,-.15),(0,-.13)]
        d=cevir(pr,(0,0,0),mat(re,.35,.5),'h',72); m=d.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=2; d.rotation_euler=(math.radians(62),math.radians(14),0)
        if o2:
            w=mat('#DDF6FF',.2,.8,isik=.7)
            for a in (35,125,215,305):
                q=math.radians(a); v=d.rotation_euler.to_matrix()@Vector((.70*math.cos(q),.70*math.sin(q),.34)); kure(.15,v,w,'o2'); kure(.11,v+Vector((.17,-.03,.07)),w,'o2')
        c=kamera((0,-20,0),(0,0,0)); c.data.type='ORTHO'; c.data.ortho_scale=2.5; ayar(260,260,90,True); cek(BU+'e/'+ad+'.png')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
