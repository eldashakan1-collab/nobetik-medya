# 3D yazi ve konusma balonu uretici. python yazi3d.py liste.json cikti_klasoru   (bl/bin/python ile)
# oge: {"ad":..,"satir":[["metin",boy,"#on","#yan"],...],"en":piksel,"egim":[x,y,z] derece,"kal":kalinlik}  veya  {"ad":..,"balon":["satir1","satir2"],"renk":"#yazi","zemin":"#balon","kuyruk":"sol|sag|orta|alt","en":piksel}
import json,sys,time
from ortak import *
import bpy
from mathutils import Matrix,Euler
def olcu(o): bpy.context.view_layer.update(); P=[o.matrix_world@Vector(c) for c in o.bound_box]; return min(p.x for p in P),max(p.x for p in P),min(p.z for p in P),max(p.z for p in P)
def iki_renk(o,on,yan):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.data.materials.clear(); o.data.materials.append(on); o.data.materials.append(yan)
    for p in o.data.polygons: p.material_index=0 if p.normal.z>.8 else 1; p.use_smooth=False
    return o
def kok(objs,rot):
    e=bpy.data.objects.new('kok',None); bpy.context.collection.objects.link(e); bpy.context.view_layer.update()
    for o in objs: o.parent=e
    e.rotation_euler=[math.radians(r) for r in rot]; bpy.context.view_layer.update(); return e
def isiklar(D,sicak=True,kis=1.):
    ortam("#FFFFFF",.70); alan((-1.6*D,-2.6*D,2.4*D),(0,0,0),1.6*D,52*D*D,'#FFF4E2'); alan((2.2*D,-1.8*D,.6*D),(0,0,0),1.4*D,18*D*D,'#DCE3FF'); alan((0,-1.4*D,-2.2*D),(0,0,0),1.2*D,10*D*D,'#FFE1F3')
def cerceve(objs,en,pay=.035):
    """kamerayi nesnelere oturt, cikti boyunu ayarla"""
    bpy.context.view_layer.update(); P=[o.matrix_world@Vector(c) for o in objs if o.type in('MESH','FONT','CURVE') for c in o.bound_box]
    x0,x1,z0,z1=min(p.x for p in P),max(p.x for p in P),min(p.z for p in P),max(p.z for p in P); w,h=(x1-x0)*(1+2*pay),(z1-z0)*(1+2*pay)+.02*(x1-x0); cx,cz=(x0+x1)/2,(z0+z1)/2; d=2.4*max(w,h)
    c=bpy.data.cameras.new('k'); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; o=bpy.data.objects.new('k',c); bpy.context.collection.objects.link(o); o.location=(cx,-d,cz); bak(o,(cx,0,cz)); c.lens=36/(w*1.06)*d; bpy.context.scene.camera=o
    return int(en*1.0),int(round(en*h/w)),max(w,h)
def uret(g,yol,ornek=40):
    temiz(); T=[]
    if 'satir' in g:
        y=0; aral=g.get('aralik',.93)
        for t,b,on,yan in g['satir']:
            f=g.get('font','Inter-Black'); k=g.get('kal',.13)*b
            o=yazi(t,f,b,(0,0,0),None,k,.012*b,aralik=g.get('sik',.955),seg=2); x0,x1,z0,z1=olcu(o); 
            o=iki_renk(o,mat(on,.28,.5,isik=g.get('isik',.10)),mat(yan,.4,.3)); o.location.z=y-b*.5; o.location.x=(-x0 if g.get('hiza')=='sol' else -(x0+x1)/2)+g.get('kay',0)*len(T); y-=b*aral; T.append(o)
        kok(T,g.get('egim',[-14,-4,0])); w,h,D=cerceve(T,g['en'])
    else:
        L=g['balon']; b=1.0; R=mat(g['renk'],.4,.2); y=0; X=0
        for t in L:
            o=yazi(t,g.get('font','Inter-ExtraBold'),b,(0,0,0),R,.03,.006,aralik=.98,seg=2); x0,x1,z0,z1=olcu(o); o.location.x=-(x0+x1)/2; o.location.z=y-b*.5; X=max(X,x1-x0); y-=b*1.08; T.append(o)
        Z=mat(g.get('zemin','#FFFFFF'),.32,.45,isik=g.get('isik',.42)); hh=-y+.0; cz=y/2+.04; kx,kz=.62,.42; bw,bh=X+2*kx,hh+2*kz; r=min(.62,bh*.42)
        k=g.get('kuyruk','orta'); kx0,yon={'sol':(-bw*.30,-.55),'sag':(bw*.30,.55),'orta':(0,.12)}.get(k,(0,0)) if isinstance(k,str) else (k*bw/2,g.get('yon',0)*.55); up=g.get('yukari',False)
        sn=max(0,bw/2-r-.40); kx0=min(max(kx0,-sn),sn)      # kisa balonda kuyruk koseye tasmasin (ince cizgi hatasi)
        N=[]; n=14
        def kose(cx,cz_,a0):
            for i in range(n+1): q=math.radians(a0+90*i/n); N.append((cx+r*math.cos(q),cz_+r*math.sin(q)))
        kose(bw/2-r,bh/2-r,0); 
        if k!='yok' and up: N+=[(kx0+.36,bh/2),(kx0+yon,bh/2+.66),(kx0-.36,bh/2)]
        kose(-bw/2+r,bh/2-r,90); kose(-bw/2+r,-bh/2+r,180)
        if k!='yok' and not up: N+=[(kx0-.36,-bh/2),(kx0+yon,-bh/2-.66),(kx0+.36,-bh/2)]
        kose(bw/2-r,-bh/2+r,270)
        c=bpy.data.curves.new('balon','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.12; c.bevel_depth=.13; c.bevel_resolution=8; sp=c.splines.new('POLY'); sp.points.add(len(N)-1); sp.use_cyclic_u=True
        for p,q in zip(sp.points,N): p.co=(q[0],q[1],0,1)
        B=bpy.data.objects.new('balon',c); bpy.context.collection.objects.link(B); c.materials.append(Z); B.rotation_euler=(math.radians(90),0,0); B.location=(0,.27,cz); bpy.context.view_layer.update()
        bpy.ops.object.select_all(action='DESELECT'); B.select_set(True); bpy.context.view_layer.objects.active=B; bpy.ops.object.convert(target='MESH'); B=bpy.context.object
        for p in B.data.polygons: p.use_smooth=True
        w_=B.modifiers.new('n','WEIGHTED_NORMAL'); T.append(B)
        kok(T,g.get('egim',[-6,-3,0])); w,h,D=cerceve(T,g['en'])
    isiklar(D*.62); ayar(w,h,ornek,True,100,.03); bpy.context.scene.view_settings.exposure=g.get('poz',.0); cek(yol); return w,h
if __name__=='__main__':
    L=json.load(open(sys.argv[1])); K=sys.argv[2].rstrip('/')+'/'; os.makedirs(K,exist_ok=True); sec=set(sys.argv[3].split(',')) if len(sys.argv)>3 else None
    for g in L:
        if sec and g['ad'] not in sec: continue
        t=time.time(); w,h=uret(g,K+g['ad']+'.png'); print(g['ad'],w,h,round(time.time()-t,1),'sn',flush=True)
