import sys,time; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import bpy
from lib.core import *; from lib import valley, giant as gi; from lib.stage import *; import lib.bloc; from lib import hero
out,W,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); t=time.time(); setup(W,W*16//9,8); sk=Sky(); c=camera(); c.data.clip_end=1500
g,at,n=valley.build(); print('roofs',n,'build',round(time.time()-t,1)); exec(open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/open_frame_cam.py').read())
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=24; s.render.image_settings.file_format='PNG'; s.render.filepath=out; b=__import__('os').environ.get('CROP');
if b: s.render.use_border=True; s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_min_y,s.render.border_max_x,s.render.border_max_y=[float(x) for x in b.split(',')]
t=time.time(); bpy.ops.render.render(write_still=True); print('render',round(time.time()-t,1))
