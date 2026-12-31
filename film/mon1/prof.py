import sys,time,os; q=sys.argv[1]; sys.argv=['x','brak']; exec(open('kadry.py').read().split("for n in L:")[0])
a,b,f=U['S20']; czysto(); ustawienia(540,960,6); s=bpy.context.scene; s.render.threads_mode='FIXED'; s.render.threads=4; an,R,op=f(); s=bpy.context.scene; c=s.cycles; S='/tmp/claude-0/s/730368322119/scratchpad/'
s.render.use_border=s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=.15,.9,.3,.85
an(a); zrob(S+'x_.png')
def T(n,i):
    an(a+.1*i); z=time.time(); zrob(S+f'v_{n}.png'); print(n,round(time.time()-z,2),flush=True)
if q=='1':
    T('baza',1); c.transparent_max_bounces=4; c.transmission_bounces=2; T('przezr',2); c.diffuse_bounces=1; c.max_bounces=3; T('odb1',3); c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=1; T('fastgi',4); c.adaptive_threshold=.15; c.adaptive_min_samples=3; T('adapt',5); c.samples=1; T('1probka',6)
