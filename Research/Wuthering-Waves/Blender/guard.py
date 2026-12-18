"""07 / Native Eevee soft shadow guard experiment. Same procedure as native.py, derivative of our own test."""
import sys,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from native import bpy,FILE,TESTS,setpose
TARGET=ROOT/'07_EyeBand_Lab.blend'
def apply_guard(m):
 t=m.node_tree;n=t.nodes;links=t.links
 def op(kind,label,x,y):
  nd=n.new('ShaderNode'+kind);nd.name=label;nd.label=label;nd.location=x,y;nd.width=165
  return nd
 coords=op('TexCoord','Relief height reference',-1940,-515)
 z=op('SeparateXYZ','Local Z',-1700,-510)
 links.new(coords.outputs['Generated'],z.inputs[0])
 ramp=op('MapRange','Guard at mark band',-1450,-493);ramp.interpolation_type='SMOOTHSTEP';ramp.clamp=True
 ramp.inputs['From Min'].default_value=.49;ramp.inputs['From Max'].default_value=.68
 ramp.inputs['To Min'].default_value=.0;ramp.inputs['To Max'].default_value=.62
 links.new(z.outputs['Z'],ramp.inputs['Value'])
 sh=n['Cast shadow per light'];sh.location=(-1700,-215)
 inv=op('Math','Cast coverage',-1450,-215);inv.operation='SUBTRACT';inv.inputs[0].default_value=1
 links.new(sh.outputs['Color'],inv.inputs[1])
 mul=op('Math','Soft occlusion mask',-1220,-210);mul.operation='MULTIPLY';links.new(inv.outputs[0],mul.inputs[0]);links.new(ramp.outputs['Result'],mul.inputs[1])
 final=op('Math','Allowed visibility',-948,-175);final.operation='SUBTRACT';final.inputs[0].default_value=1;links.new(mul.outputs[0],final.inputs[1])
 vis=n['Visible color']
 for l in list(vis.inputs[1].links):links.remove(l)
 links.new(final.outputs[0],vis.inputs[1])
def main():
 bpy.ops.wm.open_mainfile(filepath=str(FILE),load_ui=False,use_scripts=False)
 bpy.context.preferences.filepaths.save_version=0
 s=bpy.context.scene
 m=bpy.data.objects['C_relief'].data.materials[0]
 apply_guard(m)
 s.name='07 / Occlusion guard, native EEVEE'
 s['study']='A flat, B two tones only, C two tones + guarded shadow. Sun-only. Use F12. Cycles fallback is flat.'
 s['control']='Coverage = (1-ShadowRaycast) * 0.62 * smoothstep(0.49,0.68,Generated.z); visibility = 1 - coverage.'
 s.render.filepath='//Native_Guard.png'
 bpy.ops.wm.save_as_mainfile(filepath=str(TARGET),compress=True)
 bpy.ops.wm.open_mainfile(filepath=str(TARGET),load_ui=False,use_scripts=False)
 s=bpy.context.scene
 assert not bpy.data.texts and not bpy.data.libraries and not bpy.data.images.get('Generated')
 r={'version':bpy.app.version_string,'sha256':hashlib.sha256(TARGET.read_bytes()).hexdigest(),'objects':len(bpy.data.objects),'tests':{}}
 if 'render'in sys.argv:
  for name,params in TESTS.items():
   setpose(*params);s.render.filepath=str(ROOT/('Guard_'+name+'.png'))
   assert bpy.ops.render.render(write_still=True)=={'FINISHED'}
   r['tests'][name]=params;print('DONE',name,flush=True)
 (ROOT/'guard_results.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
