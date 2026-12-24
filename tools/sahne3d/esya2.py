import json,os
# 2 Ocak (Bakivermek) ve 16 Ocak (Tek seferde) esyalari
from esya import *
def saatcihaz(z):                # masa ustu dijital saat, parlak rakam
    g=mat('#1B2350',.30,.5); y=mat('#0A0F2B',.18,.6); R=mat('#FFB31A',.4,isik=1.9); kutu((2.5,.62,1.12),(0,.05,0),g,.20,8,ad='govde'); kutu((2.22,.06,.84),(0,-.27,0),y,.10,6,ad='ekran'); s,d=z.split(':')
    for t,x in((s[0],-.80),(s[1],-.36),(d[0],.36),(d[1],.80)): yazi(t,'Inter-Black',.80,(x,-.32,-.01),R,.012,.004,ad='rakam')
    for dz in(.15,-.15): kure(.062,(0,-.32,dz),R,ad='nokta',seg=20,olc=(1,.5,1))
    kutu((.5,.24,.10),(0,.05,.60),mat('#EF4444',.35,.5),.045,5,ad='dugme')
def kadran():
    b=mat('#FFFFFF',.35,.4,isik=.10); k=mat('#1B2350',.35,.4); s=mat('#FFC72E',.35,.4,isik=.1); silindir(2.0,.34,(0,.17,0),s,.09,(90,0,0),v=128,ad='c1'); silindir(1.80,.36,(0,.15,0),b,.03,(90,0,0),v=128,ad='c2')
    for i in range(60):
        q=math.radians(i*6); bu=i%5==0; r=1.60 if bu else 1.66; kutu((.075 if bu else .028,.04,.23 if bu else .11),(math.sin(q)*r,-.045,math.cos(q)*r),k,.012 if bu else .004,3,(0,i*6,0),ad='cz')
    for i,t in enumerate(('12','1','2','3','4','5','6','7','8','9','10','11')): q=math.radians(i*30); yazi(t,'Inter-Black',.34,(math.sin(q)*1.26,-.05,math.cos(q)*1.26),k,.012,.004,ad='rk')
def kol(L,w,c): m=mat(c,.3,.5,isik=.05); kutu((w,.07,L),(0,0,L/2-.16),m,w*.42,6,ad='kol'); 
def akrep(): kol(1.05,.15,'#1B2350')
def yelkovan(): kol(1.62,.105,'#EF4444')
def tas(h,z,r): kutu((1,.62,1),(0,0,0),mat(z,.32,.5,isik=.12),.20,8,ad='tas'); yazi(h,'Inter-Black',.80,(0,-.325,-.01),mat(r,.35,.3,isik=.2),.035,.012,ad='harf')
def dosya(c,c2,ad_): # yatik klasor
    m=mat(c,.45,.3); p=mat('#FFFFFF',.6,isik=.05); kutu((2.3,1.5,.05),(0,0,0),m,.03,4,ad='alt')
    for i in range(3): kutu((2.12,1.36,.035),(.02*i,-.03+.01*i,.05+i*.045),p,.008,2,(0,0,(-1.5,1,.4)[i]),ad='kagit')
    kutu((2.3,1.5,.05),(0,0,.20),m,.03,4,(0,0,0),ad='ust'); kutu((.60,.10,.05),(-.6,-.80,.20),m,.02,3,ad='sekme'); kutu((.9,.02,.12),(.3,-.765,.10),mat(c2,.4,.2,isik=.1),.01,2,ad='et')
def koli():
    m=mat('#D9A066',.7); kutu((2.1,1.35,.95),(0,0,0),m,.03,3,ad='koli'); kutu((.34,1.37,.965),(0,0,0),mat('#F2DDB5',.5,.2),.03,3,ad='bant'); b=mat('#FFFFFF',.4,.2,isik=.1); kutu((.62,.02,.44),(-.62,-.685,-.05),b,.03,3,ad='et'); r=mat('#EF4444',.4,.3,isik=.1); kutu((.30,.03,.10),(-.62,-.70,-.05),r,.02,3,ad='a'); kutu((.10,.03,.30),(-.62,-.70,-.05),r,.02,3,ad='a')
def pano(c):  # klipsli pano (yatik)
    kutu((1.6,2.0,.07),(0,0,0),mat(c,.5,.3),.05,4,ad='pano'); kutu((1.42,1.72,.02),(0,-.06,.05),mat('#FFFFFF',.6,isik=.06),.01,2,ad='k'); kutu((.62,.20,.10),(0,.88,.08),mat('#C9CFDD',.25,0,.9),.04,4,ad='klips')
    for i in range(6): kutu((.9 if i%2 else 1.1,.05,.012),(-.1,.55-i*.24,.066),mat('#9DB0E8',.6),.004,2,ad='sat')
def caybardak(buz=False):
    P=[(.0,.0),(.32,.0),(.36,.06),(.34,.20),(.26,.45),(.24,.55),(.31,.85),(.36,1.05)]; cevir([(.0,.0),(.55,.0),(.66,.05),(.70,.12),(.62,.09),(.0,.07)],(0,0,-.10),mat('#FFFFFF',.2,.6,isik=.05),ad='tabak'); torus(.50,.018,(0,0,-.012),mat('#EF4444',.3,.4),ad='cizgi')
    cevir(P+[(.345,1.05),(.29,.85),(.225,.55),(.245,.45),(.32,.20),(.0,.08)],(0,0,0),mat('#FFFFFF',.03,cam=1.),ad='bardak'); cevir([(.0,.09),(.31,.20),(.238,.45),(.218,.55),(.278,.80),(.0,.80)],(0,0,0),mat('#C2410C' if not buz else '#8A5A44',.08,cam=.45,isik=.12),ad='cay')
    silindir(.022,1.25,(.12,.02,.72),mat('#D7DBE6',.2,0,1.),rot=(6,14,0),v=20,ad='kasik')
    if buz:
        for (x,y,z,r) in((-.09,-.06,.86,20),(.10,-.03,.90,-25),(.0,.08,.98,40)): kutu((.17,.17,.17),(x,y,z),mat('#DDF1FF',.05,.6,isik=.35),.03,4,(r,r*.6,r),ad='buz')
def kupa():
    a=mat('#FFC02E',.22,.6,.55); k=mat('#1B2350',.35,.4); cevir([(0,.0),(.10,.02),(.12,.22),(.30,.36),(.52,.62),(.60,1.00),(.62,1.22),(.57,1.22),(.54,1.00),(.46,.68),(.0,.45)],(0,0,.42),a,ad='kupa'); cevir([(0,0),(.40,0),(.40,.05),(.16,.16),(.10,.44),(0,.44)],(0,0,.24),a,ad='ayak'); silindir(.50,.26,(0,0,.12),k,.03,ad='taban'); kutu((.62,.03,.15),(0,-.49,.12),a,.02,3,ad='pl')
    for s_ in(-1,1): boru([(s_*.52,0,1.42),(s_*.86,0,1.48),(s_*.98,0,1.20),(s_*.80,0,.92),(s_*.46,0,.86)],.052,a,ad='kulp')
    P=[]; 
    for i in range(10): q=math.radians(90+i*36); r=.27 if i%2==0 else .115; P.append((r*math.cos(q),r*math.sin(q)))
    c=bpy.data.curves.new('y','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.03; c.bevel_depth=.02; sp=c.splines.new('POLY'); sp.points.add(9); sp.use_cyclic_u=True
    for p_,q_ in zip(sp.points,P): p_.co=(q_[0],q_[1],0,1)
    o=bpy.data.objects.new('yildiz',c); bpy.context.collection.objects.link(o); o.rotation_euler=(math.radians(90),0,0); o.location=(0,-.62,1.18); c.materials.append(mat('#FFFFFF',.3,.5,isik=.3))
def kitap(parca):
    """acik sozluk; parca: 'taban' | 'a' | 'b' | 'c'"""
    kap=mat('#F59E0B',.45,.35); sy=mat('#FFFBF0',.75); W_,L=1.75,2.35
    if parca=='taban':
        kutu((2*W_+.26,L+.20,.10),(0,0,-.30),kap,.05,5,ad='kapak'); 
        for s in(-1,1):
            V=[];n=26
            for i in range(n+1): u=i/n; x=s*(u*W_); z=.10*math.sin(min(1,u*3.2)*math.pi/2)*(1-.30*u)-.02; V.append((x,z))
            me=bpy.data.meshes.new('say'); P=[(x,-L/2,z) for x,z in V]+[(x,L/2,z) for x,z in V]+[(x,-L/2,-.25) for x,z in V]+[(x,L/2,-.25) for x,z in V]; m=n+1; F=[]
            for i in range(n): F+= [(i,i+1,m+i+1,m+i),(2*m+i,3*m+i,3*m+i+1,2*m+i+1),(i,2*m+i,2*m+i+1,i+1),(m+i,m+i+1,3*m+i+1,3*m+i)]
            F+=[(n,2*m+n,3*m+n,m+n)]; me.from_pydata(P,[],F); me.update(); o=bpy.data.objects.new('say',me); bpy.context.collection.objects.link(o); o.data.materials.append(sy); 
            for k in range(7): kutu((.012,L*1.001,.004),(s*(W_+.002),0,-.22+k*.045),mat('#E4DCC6',.8),0,ad='cz')
        random.seed(6); g=mat('#C9C2B0',.8)
        for i in range(17): L_=random.uniform(.8,1.3); kutu((L_,.045,.006),(-W_+.20+L_/2,L/2-.32-i*.115,.075-.0),g,.002,1,ad='satir')
        kutu((.11,L*.80,.012),(-.20,-L*.16,.092),mat('#EF4444',.5,.2),.004,2,(0,0,2),ad='ayrac')
        return
    X0=.17; Z=.088
    def y(t,f,b,x,yy,on,yan,kal=.012):
        o=yazi(t,f,b,(0,0,0),None,kal,.0015,hiza='LEFT',rot=(0,0,0),ad='yz',seg=1); o=iki_renk(o,mat(on,.5,.1,isik=.06),mat(yan,.5)); o.location=(x,yy,Z); return o
    K_,KY='#1B2350','#8A9AE8'; G_,GY='#5B6477','#B9C0CF'; R_,RY='#DC2626','#F9A8A8'
    KT=json.load(open(os.environ['NB_KITAP'])) if os.environ.get('NB_KITAP') else None
    if KT:
        if parca=='a': y(KT['a'][0],'Inter-Black',.292,X0,.84,K_,KY,.022); y(KT['a'][1],'Fraunces-Italic',.17,X0+.01,.585,G_,GY,.005); kutu((1.50,.020,.012),(X0+.74,.455,Z),mat(R_,.4,.2,isik=.08),.004,2,ad='yz')
        if parca=='b': y('1. Sözlükte','Inter-ExtraBold',.150,X0,.265,G_,GY,.006); y(KT['b'][0],'Fraunces-Italic',.250,X0,.035,K_,KY); y(KT['b'][1],'Fraunces-Italic',.250,X0,-.195,K_,KY)
        if parca=='c': y('2. Serviste','Inter-ExtraBold',.150,X0,-.475,R_,RY,.006); y(KT['c'][0],'Inter-Black',.200,X0,-.700,R_,RY,.020); y(KT['c'][1],'Inter-Black',.200,X0,-.930,R_,RY,.020)
        return
    if parca=='a': y('bakıvermek','Inter-Black',.292,X0,.84,K_,KY,.022); y('fiil','Fraunces-Italic',.17,X0+.01,.585,G_,GY,.005); kutu((1.50,.020,.012),(X0+.74,.455,Z),mat(R_,.4,.2,isik=.08),.004,2,ad='yz')
    if parca=='b': y('1. Sözlükte','Inter-ExtraBold',.150,X0,.265,G_,GY,.006); y('Kısa bir göz','Fraunces-Italic',.250,X0,.035,K_,KY); y('atmak.','Fraunces-Italic',.250,X0,-.195,K_,KY)
    if parca=='c': y('2. Serviste','Inter-ExtraBold',.150,X0,-.475,R_,RY,.006); y('En az 40 dakika','Inter-Black',.200,X0,-.700,R_,RY,.020); y('süren iş.','Inter-Black',.200,X0,-.930,R_,RY,.020)
def kitap_cek(K,en=1120):
    for p in('taban','a','b','c'):
        temiz(); kitap(p); ortam('#FFFFFF',.55); alan((-2.6,-3.0,4.6),(.4,0,0),2.2,300,'#FFF1DC'); alan((3.4,1.5,3.6),(.4,0,0),2.2,110,'#DCE3FF'); c=bpy.data.cameras.new('k'); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; o=bpy.data.objects.new('k',c); bpy.context.collection.objects.link(o); o.location=(.72,-3.5,6.2); bak(o,(.72,-.06,0)); c.lens=36/2.62*7.0; bpy.context.scene.camera=o; ayar(en,int(en*1.32),48,True,100,.03); t=time.time(); cek(K+f'kitap-{p}.png'); print('kitap',p,round(time.time()-t,1),flush=True)
E={}
for z in('03:17','03:26','03:41','03:52','03:57','03:24','05:40','07:30'): E['saat-'+z.replace(':','')]=((lambda z=z:saatcihaz(z)),560,(-8,0,0))
E.update({'kadran':(kadran,1120,(0,0,0)),'akrep':(akrep,None,(0,0,0)),'yelkovan':(yelkovan,None,(0,0,0)),'tasB':(lambda:tas('B','#FFFFFF','#1B2350'),210,(-10,0,10)),'tasK':(lambda:tas('K','#FFFFFF','#1B2350'),210,(-10,0,-10)),'tasS':(lambda:tas('?','#FFC72E','#7A2B00'),210,(-10,0,0)),
 'dosya1':(lambda:dosya('#EF4444','#FFFFFF',1),620,(24,0,0)),'dosya2':(lambda:dosya('#FBBF24','#FFFFFF',1),620,(24,0,0)),'dosya3':(lambda:dosya('#10B981','#FFFFFF',1),620,(24,0,0)),'dosya4':(lambda:dosya('#8B5CF6','#FFFFFF',1),620,(24,0,0)),'koli':(koli,560,(14,0,0)),'pano':(lambda:pano('#F472B6'),520,(24,0,0)),'kupa':(kupa,420,(6,0,0)),'cay':(lambda:caybardak(False),300,(16,0,0)),'cay2':(lambda:caybardak(True),300,(16,0,0))})
if __name__=='__main__':
    K=sys.argv[1].rstrip('/')+'/'; os.makedirs(K,exist_ok=True)
    for ad in (sys.argv[2].split(',') if len(sys.argv)>2 else list(E)+['kitap']):
        if ad=='kitap': kitap_cek(K); continue
        t=time.time(); temiz(); f,en,eg=E[ad]; f()
        if ad in('akrep','yelkovan'):       # donme merkezi tam ortada: kare tuval
            T=mesh(); c=bpy.data.cameras.new('k'); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; o=bpy.data.objects.new('k',c); bpy.context.collection.objects.link(o); o.location=(0,-12,0); bak(o,(0,0,0)); c.lens=36/4.24*12; bpy.context.scene.camera=o; w=h=1120; D=4.
        else: T=mesh(); kok(T,eg); w,h,D=cerceve(T,en,.03)
        isiklar(D*.62); ayar(w,h,48,True,100,.03); cek(K+ad+'.png'); print(ad,w,h,round(time.time()-t,1),flush=True)
