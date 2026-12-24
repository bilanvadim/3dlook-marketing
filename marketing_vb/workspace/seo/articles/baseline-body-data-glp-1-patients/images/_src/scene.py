import bpy,math,sys,random
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
W=int(sys.argv[1]);S=int(sys.argv[2]);out=sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(n,col,r=.4,m=0,emit=None,coat=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF']
    c=[((v/255+.055)/1.055)**2.4 if v>10 else v/255/12.92 for v in col]+[1]
    b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=emit
    return M
def rbox(n,x,y,z,rad,M,bev=.03,loc=(0,0,0)):
    # rounded rectangle extruded in z
    v=[];k=14
    for cx,cy,a0 in((x/2-rad,y/2-rad,0),(-x/2+rad,y/2-rad,90),(-x/2+rad,-y/2+rad,180),(x/2-rad,-y/2+rad,270)):
        for i in range(k+1):
            a=math.radians(a0+90*i/k);v.append((cx+rad*math.cos(a),cy+rad*math.sin(a)))
    N=len(v);V=[(p[0],p[1],-z/2) for p in v]+[(p[0],p[1],z/2) for p in v]
    F=[tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    me.materials.append(M);o.location=loc
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=5;b.limit_method='ANGLE';b.angle_limit=math.radians(50)
    for p in me.polygons:p.use_smooth=True
    w=o.modifiers.new('w','WEIGHTED_NORMAL');w.keep_sharp=True
    return o
def group(objs,loc,rot):
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e)
    for o in objs:o.parent=e
    e.location=loc;e.rotation_euler=[math.radians(a) for a in rot];return e
white=mat('white',(246,247,249),.28,coat=.4);body=mat('body',(214,218,226),.35,.2);steel=mat('steel',(168,176,190),.38,.5)
dark=mat('dark',(10,16,48),.45);screen=mat('screen',(238,241,248),.25,emit=.32);line=mat('line',(20,61,255),.4,emit=.7)
# scale
s=[rbox('base',3.5,3.3,.16,.42,body,.05,(0,0,.09)),rbox('top',3.6,3.4,.09,.46,white,.035,(0,0,.215)),
   rbox('disp',1.15,.46,.02,.12,dark,.006,(0,1.12,.266)),rbox('pl',.62,1.5,.014,.2,steel,.005,(-.95,-.35,.264)),rbox('pr',.62,1.5,.014,.2,steel,.005,(.95,-.35,.264))]
group(s,(.42,.55,0),(0,0,-13))
# phone standing, screen toward the camera (built in xy, z = thickness)
p=[rbox('pb',1.72,3.5,.17,.27,dark,.045),rbox('ps',1.58,3.36,.02,.21,screen,.004,(0,0,.082)),rbox('isl',.42,.11,.01,.054,dark,0,(0,1.5,.095))]
def br(x,y,sx,sy):
    return [rbox('b1',.3,.045,.008,.02,line,0,(x-sx*.13,y,.096)),rbox('b2',.045,.3,.008,.02,line,0,(x,y-sy*.13,.096))]
for sx in(-1,1):
    for sy in(-1,1): p+=br(sx*.56,.2+sy*.98,sx,sy)
p+=[rbox('sh',.36,.36,.008,.179,line,0,(0,-1.27,.096)),rbox('sh2',.27,.27,.01,.134,screen,0,(0,-1.27,.098))]
group(p,(-2.0,1.75,1.74),(80,0,12))
# tape texture
L=11.0;H=.42;px=int(L*220);im=Image.new('RGB',(px,int(H*220)),(250,247,238));d=ImageDraw.Draw(im)
f=ImageFont.truetype('/root/.fonts/satoshi/Satoshi-Bold.otf',38);h=im.size[1];cm=.2*220
for i in range(int(px/cm*2)):
    x=i*cm/2;d.line([(x,0),(x,h*(.36 if i%2==0 else .2))],fill=(5,15,64),width=4)
    if i%4==0 and i: d.text((x,h*.72),str(i//2),font=f,fill=(5,15,64),anchor='mm')
im.save('tape.png')
def pt(t):
    # spiral then tail; returns pos, tilt
    turns=4.2;sl=.72
    if t<sl:
        a=2*math.pi*turns*(t/sl);r=.26+.105*turns*(t/sl);return Vector((r*math.cos(a),r*math.sin(a),0)),0
    return None,None
# numeric path with constant arc length
P=[];a=0;ds=L/900
while len(P)<560:
    r=.24+.062*a/(2*math.pi)*1.6;P.append(Vector((r*math.cos(a),r*math.sin(a),0)));a+=ds/r
dirv=(P[-1]-P[-2]).normalized();ang=math.atan2(dirv.y,dirv.x);pos=P[-1].copy();T=[0]*len(P)
n=275
for i in range(n):
    q=i/n;ang+=(.006 if q<.25 else -.0105 if q<.65 else .013);pos=pos+Vector((math.cos(ang),math.sin(ang),0))*ds;P.append(pos.copy());T.append(min(1,q/.55)**1.5*(3-2*min(1,q/.55)) if q<.55 else 1)
V=[];F=[];UV=[]
for i,q in enumerate(P):
    t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();nrm=Vector((t.y,-t.x,0));th=T[i]*math.radians(86)
    up=Vector((0,0,1))*math.cos(th)+nrm*math.sin(th)
    b=q+Vector((0,0,.015));V+=[b,b+up*H]
for i in range(len(P)-1):F.append((2*i,2*i+2,2*i+3,2*i+1))
me=bpy.data.meshes.new('tape');me.from_pydata(V,[],F);uv=me.uv_layers.new()
for pl in me.polygons:
    pl.use_smooth=True
    for li in pl.loop_indices:
        vi=me.loops[li].vertex_index;uv.data[li].uv=((vi//2)/len(P),vi%2)
tm=mat('tape',(255,255,255),.5);tx=tm.node_tree.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load('//tape.png' if False else __import__('os').path.abspath('tape.png'))
tm.node_tree.links.new(tx.outputs[0],tm.node_tree.nodes['Principled BSDF'].inputs['Base Color']);me.materials.append(tm)
o=bpy.data.objects.new('tape',me);sc.collection.objects.link(o);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.018
o.location=(-2.75,-.95,0);o.rotation_euler=(0,0,math.radians(-22));o.scale=(1.15,)*3
# floor
bpy.ops.mesh.primitive_plane_add(size=60);fl=bpy.context.object;fl.is_shadow_catcher=True
# light
def area(loc,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=e;l.color=col;ob=bpy.data.objects.new('l',l);sc.collection.objects.link(ob);ob.location=loc
    ob.rotation_euler=(Vector((0,0,.5))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-6,-4,9),5,560,(1,.97,.94));area((7,-3,6),6,130);area((-2,9,7),5,150)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
co.location=(-1.2,-12.5,8.2);co.rotation_euler=(Vector((-.6,.35,.85))-co.location).to_track_quat('-Z','Y').to_euler()
cam.lens=46;cam.shift_x=-.235;cam.shift_y=.035
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6
sc.render.resolution_x=W;sc.render.resolution_y=int(W*1158/1774);sc.render.film_transparent=True
sc.view_settings.view_transform='Standard'
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=__import__('os').path.abspath(out)
bpy.ops.render.render(write_still=True)
