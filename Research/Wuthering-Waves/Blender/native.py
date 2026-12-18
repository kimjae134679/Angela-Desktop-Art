"""06 / Standalone independent NPR geometry and shader control study.
Uses Blender 5.3.1 native EEVEE light accumulation. No external data, no add-ons.
blender -b --factory-startup --offline-mode -Y -t 2 --python-exit-code 1 -P native.py -- render
"""
import json,sys,math,hashlib
from math import radians,sin,cos,pi
from pathlib import Path
ROOT=Path(__file__).resolve().parent
if (ROOT.parent/'.local_bpy').is_dir():sys.path.insert(0,str(ROOT.parent/'.local_bpy'))
import bpy
from mathutils import Vector
FILE=ROOT/'06_NativeLight_Lab.blend'
BASE=(.862,.561,.409)
DARK=(.449,.202,.211)
ADD=tuple(v-u for v,u in zip(BASE,DARK))
def lit(name,mode=0,base=BASE):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*base,1)
 tree=m.node_tree;tree.nodes.clear()
 def new(kind,label,x,y):
  a=tree.nodes.new('ShaderNode'+kind);a.location=(x,y);a.label=label;a.name=label;a.width=176;return a
 def link(a,src,b,dst):
  tree.links.new(a.outputs[src],b.inputs[dst])
 def rgb(a,i,t):
  a.inputs[i].default_value=(*t,1)
 flat=new('Emission','Flat / Cycles fallback',530,-360);rgb(flat,'Color',base)
 out=new('OutputMaterial','Surface / fallback',850,-360)
 link(flat,0,out,'Surface')
 if mode==0:return m
 out.target='CYCLES'
 o=new('OutputMaterial','EEVEE / native',1090,85);o.target='EEVEE'
 g=new('NewGeometry','Surface normal',-1350,625)
 e=new('LightEvaluation','Per-light direction',-1350,300)
 i=new('LightInfo','Light RGB and radiance',-1350,-15)
 d=new('VectorMath','N dot L',-1080,530);d.operation='DOT_PRODUCT';link(g,'Normal',d,0);link(e,'Direction',d,1)
 t=new('Math','Hard two-tone threshold',-838,525);t.operation='GREATER_THAN';t.inputs[1].default_value=.36;link(d,'Value',t,0)
 b=new('Math','Cutoff mask',-588,435);b.operation='MULTIPLY';link(t,0,b,0);link(e,'Mask',b,1)
 p=new('Math','Energy / PI',-335,395);p.operation='MULTIPLY';link(b,0,p,0);link(i,'Power',p,1)
 source=(i,'Color')
 if mode==2:
  c=new('ShadowRaycast','Cast shadow per light',-1050,-200);c.inputs['Softness'].default_value=.1
  vis=new('VectorMath','Visible color',-601,-12);vis.operation='MULTIPLY';link(i,'Color',vis,0);link(c,'Color',vis,1)
  source=(vis,'Vector')
 v=new('VectorMath','Band times intensity',-90,240);v.operation='SCALE';link(*source,v,0);link(p,0,v,'Scale')
 a=new('LightAccumulation','Native diffuse sum',180,225)
 link(v,'Vector',a,'Diffuse Light');rgb(a,'Diffuse Color',ADD)
 for s in ('Glossy Light','Transmission Light'):rgb(a,s,(0,0,0))
 floor=new('Emission','Fixed shadow fill',210,-160);rgb(floor,'Color',DARK)
 z=new('AddShader','Fill + key',730,100);link(a,0,z,0);link(floor,0,z,1);link(z,0,o,'Surface')
 return m
def obj(name,d):o=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(o);return o
def panel(n,x,mat,shade):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=80,ring_count=48,radius=1,location=(x,0,0))
 ob=bpy.context.object;ob.name=n+'_relief';ob.data.materials.append(mat)
 for v in ob.data.vertices:
  a,b,c=v.co
  v.co=(a*.046*(1-.09*max(0,-c)),b*.034,c*.053)
 for p in ob.data.polygons:p.use_smooth=True
 ob.data.update()
 # A deliberately asymmetrical, suspended front fin; it casts a second shape on the relief.
 path=[(-.043,.021),(-.029,.039),(-.012,.046),(.006,.047),(.026,.040),(.038,.028),(.028,.011),(.017,.022),(.003,.024),(-.012,.010),(-.016,.025),(-.031,.022)]
 N=len(path)
 coords=[(a,b,c) for b in (-.043,-.048)for a,c in path]
 faces=[tuple(range(N)),tuple(range(2*N-1,N-1,-1))]+[(j,(j+1)%N,N+(j+1)%N,N+j) for j in range(N)]
 mesh=bpy.data.meshes.new(n+'_fin');mesh.from_pydata(coords,[],faces);mesh.update();mesh.materials.append(shade)
 fin=obj(n+'_fin',mesh);fin.location.x=x
 assert not mesh.validate()
def setup():
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.context.preferences.filepaths.use_scripts_auto_execute=False;bpy.context.preferences.filepaths.save_version=0
 s=bpy.context.scene;s.name='06 / Native EEVEE three controls'
 s.render.engine='BLENDER_EEVEE';s.render.threads_mode='FIXED';s.render.threads=2
 s.eevee.taa_render_samples=8;s.render.resolution_x=1152;s.render.resolution_y=448;s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.view_settings.view_transform='Standard';s.view_settings.look='None'
 s.world=bpy.data.worlds.new('Slate');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.032,.055,.086,1)
 shade=lit('00 / fin',0,(.113,.246,.347))
 for n,j,x in [('A',0,-.12),('B',1,0),('C',2,.12)]:
  panel(n,x,lit(n+[' Flat',' Banded',' Banded with cast'][j],j),shade)
 for n in ['Key','Fill']:
  sun=bpy.data.lights.new(n,'SUN');sun.color=(1,1,1);sun.angle=radians(.4);sun.use_shadow=True
  obj(n,sun)
 s.camera=obj('Camera',bpy.data.cameras.new('Orthographic'))
 c=s.camera.data;c.type='ORTHO';c.ortho_scale=.36;c.clip_start=.001;c.clip_end=4
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    sp=area.spaces.active;sp.region_3d.view_distance=.45;sp.region_3d.view_perspective='CAMERA';sp.clip_start=.0001;sp.overlay.show_overlays=False;sp.shading.light='FLAT';sp.shading.color_type='MATERIAL'
 s['study']='Left: flat. Centre: local shading band. Right: same plus cast-shadow mask. Cycles: all fallback to flat. EEVEE-only study. Use F12.'
 s['native']='Blender 5.3.1 Light Info, Light Evaluation, Light Accumulation, Shadow Raycast. Sun test only.'
 s.render.filepath='//Native_Control.png'
 setpose(0,-37,1,0,True)
 bpy.ops.wm.save_as_mainfile(filepath=str(FILE),compress=True)
def point(o,az,elev):
 a=radians(az);b=radians(elev);o.location=Vector((sin(a)*cos(b),-cos(a)*cos(b),sin(b)))*.65;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
def setpose(yaw,az,k,f,sh):
 point(bpy.context.scene.camera,yaw,0)
 for obx,ang,w in [('Key',az,k),('Fill',-az,f)]:
  ob=bpy.data.objects[obx];point(ob,ang,32);ob.data.energy=w*pi;ob.data.use_shadow=bool(sh)
 bpy.context.view_layer.update()
TESTS={'front':(0,0,1,0,True),'left':(0,-37,1,0,True),'right':(0,37,1,0,True),'no_cast':(0,-37,1,0,False),'off':(0,-37,0,0,True),'turn':(28,-37,1,0,True),'two_half':(0,-37,.5,.5,True),'two_full':(0,-37,1,1,True)}
def main():
 setup()
 bpy.ops.wm.open_mainfile(filepath=str(FILE),load_ui=False,use_scripts=False)
 s=bpy.context.scene
 assert not bpy.data.texts and not bpy.data.libraries and all(m.use_nodes for m in bpy.data.materials if m.users)
 r={'version':bpy.app.version_string,'sha256':hashlib.sha256(FILE.read_bytes()).hexdigest(),'objects':len(bpy.data.objects),'tests':{}}
 if 'render'in sys.argv:
  for name,params in TESTS.items():
   setpose(*params)
   s.render.filepath=str(ROOT/('Native_'+name+'.png'))
   assert bpy.ops.render.render(write_still=True)=={'FINISHED'}
   r['tests'][name]=params
   print('DONE',name,flush=True)
  setpose(*TESTS['left']);s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.use_denoising=False
  s.render.filepath=str(ROOT/'Cycles_fallback.png')
  assert bpy.ops.render.render(write_still=True)=={'FINISHED'}
 (ROOT/'native_results.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
