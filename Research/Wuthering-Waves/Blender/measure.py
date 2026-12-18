"""Read-only pixel metrics for our own paired Blender renders. Does not alter images."""
from pathlib import Path
import json,hashlib
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parent
def read(name):
  v=np.asarray(Image.open(ROOT/name).convert('RGB'),dtype=np.int16)
  assert v.shape==(448,1152,3)
  return np.split(v,3,axis=1)
def measure(a):
  A,B,C=a
  delta=B[:,:,1]-C[:,:,1]
  def roi(a,b):
    q=delta[a:b,96:288]
    return {'pixels':q.size,'gt_18':int(np.count_nonzero(q>18)),'mean':round(float(q.mean()),3),'max':int(q.max())}
  return {'mark':roi(192,225),'mark_original':roi(190,225),'under_fin':roi(125,190),'total_R255_C':int(np.sum(C[...,0]==255)),'median_centres_9x9_RGB':[np.median(x[245:254,188:197,:].reshape((-1,3)),axis=0).astype(int).tolist()for x in a]}
def main():
  d={'method':'Compare middle vs right G code, Standard, panel local coordinates x 96:288; mark y 192:225, mark_original y 190:225 (kept: one AA boundary pixel at y190 reached 19 in Cycles), under_fin y 125:190; R255 is all C pixels with red at 255; exclude turn case from direct panel comparisons (separation changes).'}
  for tag,f in [('Native','06_NativeLight_Lab.blend'),('Guard','07_EyeBand_Lab.blend')]:
    meta=json.loads((ROOT/(tag.lower()+'_results.json')).read_text())
    assert hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==meta['sha256']
    d[tag]={}
    for name in meta['tests']:
      p=read(tag+'_'+name+'.png')
      if name=='turn':continue
      q=d[tag][name]=measure(p)
      print(tag,name,q['mark']['gt_18'],q['mark']['mean'],q['mark']['max'],q['under_fin']['gt_18'],q['total_R255_C'],q['median_centres_9x9_RGB'][-1])
    assert len(d[tag])==7 and d[tag]['off']['mark']['gt_18']==d[tag]['no_cast']['mark']['gt_18']==0
    assert d[tag]['two_full']['total_R255_C']>1000 and d[tag]['two_half']['total_R255_C']==0
  d['Cycles_flat_fallback']=measure(read('Cycles_fallback.png'))
  for name in ('left','right','front'):
    assert d['Native'][name]['mark']['gt_18']>1300
    assert d['Guard'][name]['mark']['gt_18']<d['Native'][name]['mark']['gt_18']
    assert d['Guard'][name]['under_fin']['gt_18']>250
  assert d['Cycles_flat_fallback']['mark']['gt_18']==0
  (ROOT/'metrics.json').write_text(json.dumps(d,indent=2))
if __name__=='__main__':main()
