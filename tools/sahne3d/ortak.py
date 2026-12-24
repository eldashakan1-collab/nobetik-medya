# Blender yardimcilari: 3D mekan, esya ve yazi (Cycles, CPU)
import bpy,math,os,sys
from mathutils import Vector
BU=os.path.dirname(os.path.abspath(__file__))+'/'
def temiz():
    bpy.ops.wm.read_factory_settings(use_empty=True); w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
_M={}
def mat(renk,puruz=.45,kaplama=.0,metal=0.,isik=0.,sss=0.,cam=0.,ad=None):
    k=(renk,puruz,kaplama,metal,isik,sss,cam)
    m=bpy.data.materials.new(ad or renk); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(renk); I['Roughness'].default_value=puruz; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=kaplama; I['Coat Roughness'].default_value=.12
    if isik: I['Emission Color'].default_value=lin(renk); I['Emission Strength'].default_value=isik
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Scale'].default_value=.05
    if cam: I['Transmission Weight'].default_value=cam; I['IOR'].default_value=1.45
    return m
def _son(o,m,ad,yumusak=True):
    o.name=ad; 
    if m: o.data.materials.append(m)
    if yumusak and hasattr(o.data,'polygons'):
        for p in o.data.polygons: p.use_smooth=True
    return o
def pah(o,w,seg=4):
    b=o.modifiers.new('p','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(40); b.harden_normals=False
    n=o.modifiers.new('n','WEIGHTED_NORMAL'); n.keep_sharp=True; return o
def kutu(boy,kon,m,p=.02,seg=4,rot=(0,0,0),ad='kutu'):
    bpy.ops.mesh.primitive_cube_add(size=1,location=kon,rotation=[math.radians(r) for r in rot]); o=bpy.context.object; o.scale=boy; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); _son(o,m,ad); 
    if p: pah(o,p,seg)
    return o
def silindir(r,h,kon,m,p=.0,rot=(0,0,0),v=64,ad='sil'):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=v,location=kon,rotation=[math.radians(x) for x in rot]); o=_son(bpy.context.object,m,ad); 
    if p: pah(o,p,3)
    else: pah(o,.002,2)
    return o
def kure(r,kon,m,ad='kure',olc=(1,1,1),seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=seg,ring_count=seg//2,location=kon); o=_son(bpy.context.object,m,ad); o.scale=olc; return o
def koni(r1,r2,h,kon,m,p=.0,rot=(0,0,0),v=64,ad='koni'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=h,vertices=v,location=kon,rotation=[math.radians(x) for x in rot]); o=_son(bpy.context.object,m,ad)
    if p: pah(o,p,3)
    return o
def torus(R,r,kon,m,rot=(0,0,0),ad='halka'):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=72,minor_segments=18,location=kon,rotation=[math.radians(x) for x in rot]); return _son(bpy.context.object,m,ad)
def cevir(prof,kon,m,ad='torna',v=64):     # profil [(r,z)...] torna
    me=bpy.data.meshes.new(ad); V=[];F=[]; n=len(prof)
    for i in range(v):
        a=2*math.pi*i/v
        for r,z in prof: V.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(v):
        for j in range(n-1): a,b=i*n+j,((i+1)%v)*n+j; F.append((a,b,b+1,a+1))
    me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o); o.location=kon; return _son(o,m,ad)
FNT={}
def font(ad):
    if ad not in FNT or FNT[ad] not in bpy.data.fonts.values(): FNT[ad]=bpy.data.fonts.load(BU+'font/'+ad+'.ttf')
    return FNT[ad]
def yazi(t,f,boy,kon,m,kal=.03,p=.008,hiza='CENTER',rot=(90,0,0),aralik=1.,satir=.9,yan=None,ad='yazi',seg=3):
    c=bpy.data.curves.new(ad,'FONT'); c.body=t; c.font=font(f); c.size=boy; c.extrude=kal; c.bevel_depth=p; c.bevel_resolution=seg; c.align_x=hiza; c.align_y='CENTER'; c.space_character=aralik; c.space_line=satir; c.resolution_u=8
    o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); o.location=kon; o.rotation_euler=[math.radians(r) for r in rot]; c.materials.append(m); return o
def bak(o,hedef):
    d=Vector(hedef)-o.location; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
def alan(kon,hedef,boy,guc,renk='#FFFFFF',ad='isik'):
    l=bpy.data.lights.new(ad,'AREA'); l.energy=guc; l.size=boy; l.color=lin(renk)[:3]; o=bpy.data.objects.new(ad,l); bpy.context.collection.objects.link(o); o.location=kon; bak(o,hedef); return o
def nokta(kon,guc,renk='#FFFFFF',r=.05):
    l=bpy.data.lights.new('n','POINT'); l.energy=guc; l.color=lin(renk)[:3]; l.shadow_soft_size=r; o=bpy.data.objects.new('n',l); bpy.context.collection.objects.link(o); o.location=kon; return o
def ortam(renk,guc):
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=lin(renk); b.inputs[1].default_value=guc
def kamera(kon,hedef,dikey_m=None,uzak=None,mm=50,dof=None,f=2.8):
    """dikey_m: 'uzak' mesafesinde karede gorunen dikey metre"""
    c=bpy.data.cameras.new('k'); c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new('k',c); bpy.context.collection.objects.link(o); o.location=kon; bak(o,hedef)
    if dikey_m: mm=36/(2*(dikey_m/2)/uzak)
    c.lens=mm; bpy.context.scene.camera=o
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof; c.dof.aperture_fstop=f
    return o
def ayar(w=1080,h=1920,ornek=96,saydam=False,yuzde=100,esik=.02):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=ornek; c.use_adaptive_sampling=True; c.adaptive_threshold=esik; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.transparent_max_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=yuzde; s.render.film_transparent=saydam; s.render.threads_mode='FIXED'; s.render.threads=2
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if saydam else 'RGB'; s.render.image_settings.compression=15
    s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=0; s.render.use_persistent_data=True
def cek(yol,gizle=(),goster=None,saydam=None):
    s=bpy.context.scene
    if saydam is not None: s.render.film_transparent=saydam; s.render.image_settings.color_mode='RGBA' if saydam else 'RGB'
    eski={}
    for o in s.objects:
        if o.type in('CAMERA',): continue
        eski[o.name]=(o.hide_render,)
        gz=any(o.name.startswith(g) for g in gizle) or (goster is not None and o.type!='LIGHT' and not any(o.name.startswith(g) for g in goster))
        if gz: o.hide_render=True
    s.render.filepath=yol; bpy.ops.render.render(write_still=True)
    for n,(h,) in eski.items(): s.objects[n].hide_render=h
